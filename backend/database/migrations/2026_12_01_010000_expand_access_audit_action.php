<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        // Contract-access events exceed the old VARCHAR(20) in MySQL.
        Schema::table('access_audits', fn (Blueprint $table) => $table->string('action', 100)->change());
    }

    public function down(): void
    {
        throw new RuntimeException('Reducir el campo de auditoría truncaría eventos ya registrados.');
    }
};
