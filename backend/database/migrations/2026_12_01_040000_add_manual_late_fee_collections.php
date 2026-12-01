<?php
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;
return new class extends Migration {
    public function up(): void {
        Schema::create('manual_late_fee_collections', function (Blueprint $t) {
            $t->uuid('id')->primary();
            $t->foreignUuid('credit_payment_id')->constrained('credit_payments')->restrictOnDelete();
            $t->foreignUuid('loan_installment_id')->constrained('loan_installments')->restrictOnDelete();
            $t->foreignUuid('client_id')->constrained('clients')->restrictOnDelete();
            $t->foreignUuid('payer_client_id')->constrained('clients')->restrictOnDelete();
            $t->decimal('amount', 12, 2);
            $t->timestamp('created_at');
        });
    }
    public function down(): void { throw new RuntimeException('Los cobros de mora requieren conservación de su historial.'); }
};
