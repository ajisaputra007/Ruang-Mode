<?php

namespace App\Http\Controllers\Api\Admin;

use App\Enums\ReportPeriod;
use App\Exports\SalesReportSpreadsheet;
use App\Http\Controllers\Controller;
use App\Http\Resources\OrderResource;
use App\Http\Resources\ProductResource;
use App\Services\SalesReport;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Validation\Rule;
use Symfony\Component\HttpFoundation\StreamedResponse;

class ReportController extends Controller
{
    public function index(Request $request): JsonResponse
    {
        $report = $this->report($request);

        return response()->json(['data' => [
            'period' => $report->period->value,
            'period_label' => $report->period->label(),
            'summary' => $report->summary(),
            'top_products' => $report->topProducts(),
            'top_categories' => $report->topCategories(),
            'recent_orders' => OrderResource::collection($report->orders(10)),
            'low_stock_products' => ProductResource::collection(SalesReport::lowStockProducts(10)),
        ]]);
    }

    public function export(Request $request): StreamedResponse
    {
        return (new SalesReportSpreadsheet($this->report($request)))->download();
    }

    private function report(Request $request): SalesReport
    {
        $data = $request->validate(['period' => ['nullable', Rule::enum(ReportPeriod::class)]]);

        return new SalesReport(ReportPeriod::from($data['period'] ?? ReportPeriod::Today->value));
    }
}
