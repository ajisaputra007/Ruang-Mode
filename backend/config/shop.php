<?php

return [

    // Ongkos kirim flat per pesanan (Rupiah).
    'shipping_cost' => (int) env('SHOP_SHIPPING_COST', 15000),

    // Batas stok yang dianggap "menipis" pada dashboard & laporan.
    'low_stock_threshold' => (int) env('SHOP_LOW_STOCK_THRESHOLD', 10),

];
