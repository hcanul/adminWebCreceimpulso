<?php

use Illuminate\Database\Migrations\Migration;
use Spatie\Permission\Models\Permission;
use Spatie\Permission\Models\Role;
use Spatie\Permission\PermissionRegistrar;

return new class extends Migration
{
    public function up(): void
    {
        app(PermissionRegistrar::class)->forgetCachedPermissions();
        Permission::findOrCreate('documents.print', 'web');
        foreach (['Super Admin', 'Gerente General', 'Gerente', 'Caja'] as $name) {
            Role::findOrCreate($name, 'web')->givePermissionTo(['credit.view', 'documents.print']);
        }
        // Respect custom administrative profiles already configured by the owner.
        foreach (Role::where('guard_name', 'web')->whereIn('name', ['Administración', 'Administrador', 'Administradora'])->get() as $role) {
            $role->givePermissionTo(['credit.view', 'documents.print']);
        }
        app(PermissionRegistrar::class)->forgetCachedPermissions();
    }

    public function down(): void
    {
        throw new RuntimeException('Los permisos operativos se revierten explícitamente para conservar las asignaciones administrativas.');
    }
};
