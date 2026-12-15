<?php

namespace App\Exports;

use App\Services\SalesReport;
use PhpOffice\PhpSpreadsheet\Spreadsheet;
use PhpOffice\PhpSpreadsheet\Worksheet\Worksheet;
use PhpOffice\PhpSpreadsheet\Writer\Xlsx;
use Symfony\Component\HttpFoundation\StreamedResponse;

class SalesReportSpreadsheet
{
    private const MONEY = '"Rp" #,##0';

    public function __construct(private readonly SalesReport $report) {}

    public function download(): StreamedResponse
    {
        $spreadsheet = new Spreadsheet;
        $this->fill($spreadsheet->getActiveSheet());

        $fileName = sprintf('Laporan_Penjualan_%s_%s.xlsx', $this->report->period->value, now()->format('Y-m-d'));
        $writer = new Xlsx($spreadsheet);

        return response()->streamDownload(fn () => $writer->save('php://output'), $fileName, [
            'Content-Type' => 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        ]);
    }

    private function fill(Worksheet $sheet): void
    {
        $sheet->setTitle('Laporan Penjualan');
        $sheet->fromArray([
            ['LAPORAN PENJUALAN — '.config('app.name')],
            ['Periode: '.$this->report->period->label()],
            ['Diekspor: '.now()->format('d M Y H:i')],
        ]);
        $sheet->getStyle('A1')->getFont()->setBold(true)->setSize(14);

        $summary = $this->report->summary();
        $row = $this->table($sheet, 5, 'RINGKASAN', ['Keterangan', 'Nilai'], [
            ['Total Pendapatan', $summary['total_revenue']],
            ['Total Pesanan', $summary['total_orders']],
            ['Rata-rata Nilai Pesanan', $summary['average_order_value']],
        ]);
        $sheet->getStyle('B7')->getNumberFormat()->setFormatCode(self::MONEY);
        $sheet->getStyle('B9')->getNumberFormat()->setFormatCode(self::MONEY);

        $products = $this->report->topProducts()->values()
            ->map(fn ($p, $i) => [$i + 1, $p['product_name'], $p['total_qty'], $p['total_revenue']])->all();
        $start = $row + 2;
        $row = $this->table($sheet, $start, 'PRODUK TERLARIS', ['No', 'Produk', 'Qty Terjual', 'Pendapatan'], $products);
        $sheet->getStyle('D'.($start + 2).':D'.$row)->getNumberFormat()->setFormatCode(self::MONEY);

        $orders = $this->report->orders()->values()->map(fn ($o, $i) => [
            $i + 1, $o->order_number, $o->user?->name ?? '-', $o->payment_method->label(),
            $o->total, $o->created_at->format('d M Y H:i'),
        ])->all();
        $start = $row + 2;
        $row = $this->table($sheet, $start, 'DETAIL PESANAN', ['No', 'No. Pesanan', 'Pelanggan', 'Metode Bayar', 'Total', 'Tanggal'], $orders);
        $sheet->getStyle('E'.($start + 2).':E'.$row)->getNumberFormat()->setFormatCode(self::MONEY);

        foreach (range('A', 'F') as $column) {
            $sheet->getColumnDimension($column)->setAutoSize(true);
        }
    }

    /** Menulis judul + header + baris data, mengembalikan nomor baris terakhir. */
    private function table(Worksheet $sheet, int $row, string $title, array $headers, array $rows): int
    {
        $sheet->setCellValue("A{$row}", $title);
        $sheet->getStyle("A{$row}")->getFont()->setBold(true)->setSize(12);
        $sheet->fromArray($headers, null, 'A'.($row + 1));
        $sheet->getStyle('A'.($row + 1).':F'.($row + 1))->getFont()->setBold(true);

        if ($rows === []) {
            $sheet->setCellValue('A'.($row + 2), 'Tidak ada data.');

            return $row + 2;
        }

        $sheet->fromArray($rows, null, 'A'.($row + 2), true);

        return $row + 1 + count($rows);
    }
}
