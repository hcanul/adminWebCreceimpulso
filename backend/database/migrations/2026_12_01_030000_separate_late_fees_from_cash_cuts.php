<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('credit_payments', fn (Blueprint $table) => $table->decimal('cash_cut_amount', 12, 2)->nullable());
    }
    public function down(): void
    {
        throw new RuntimeException('La separación de mora debe conservarse para no alterar cortes históricos.');
    }
};
