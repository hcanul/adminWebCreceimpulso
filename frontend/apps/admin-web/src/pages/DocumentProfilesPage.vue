<template>
  <q-page class="profiles q-pa-md">
    <q-btn
      v-if="route.query.desde === 'sucursales'"
      flat
      no-caps
      icon="arrow_back"
      label="Volver a Sucursales"
      to="/administracion/sucursales"
    />
    <h1>Datos documentales por sucursal</h1>
    <p v-if="scope !== 'general'" class="text-primary text-weight-bold">
      {{ options.find((option) => option.value === scope)?.label }}
    </p>
    <p>
      Completa los teléfonos y las cuentas del control de pagos, además del domicilio y los
      firmantes de contrato y pagaré. Puedes usar datos generales o propios de cada sucursal.
    </p>
    <FilterSelect
      v-model="scope"
      label="Empresa o sucursal"
      outlined
      emit-value
      map-options
      :options="options"
      :disable="busy"
    />
    <q-banner v-if="error" class="bg-red-1 text-negative q-my-md" role="alert"
      >{{ error }}<q-btn flat label="Recargar" @click="load"
    /></q-banner>
    <q-linear-progress v-if="busy" indeterminate class="q-mt-md" />
    <q-card v-if="draft" flat bordered class="q-mt-lg"
      ><q-card-section>
        <h2>
          {{ scope === 'general' ? 'Datos generales de la empresa' : 'Configuración de sucursal' }}
        </h2>
        <q-toggle
          v-if="scope !== 'general'"
          v-model="draft.use_general"
          label="Usar los datos generales de la empresa"
          :disable="busy"
        />
        <p v-if="inherited">
          Esta sucursal utiliza el perfil general. Desactiva la opción para capturar sus propios
          datos.
        </p>
        <div class="fields">
          <q-input
            v-for="field in fields"
            :key="field.key"
            :model-value="inherited ? store.general?.fields[field.key] : draft.fields[field.key]"
            @update:model-value="
              (value) => {
                if (draft) draft.fields[field.key] = String(value ?? '');
              }
            "
            :label="field.label"
            outlined
            stack-label
            :type="field.key.includes('address') ? 'textarea' : 'text'"
            maxlength="600"
            :disable="busy || inherited"
          />
        </div>
        <h2 class="q-mt-xl">Control de pagos: teléfonos y cuentas bancarias</h2>
        <div class="fields">
          <q-input
            v-for="field in controlPhones"
            :key="field.key"
            v-model="controlView[field.key]"
            :label="field.label"
            outlined
            stack-label
            maxlength="60"
            :disable="busy || inherited"
          />
        </div>
        <p>
          Las cuentas se imprimen únicamente cuando los pagos semanales del crédito son por depósito
          bancario. Esta configuración también puede heredarse del perfil general.
        </p>
        <div
          v-for="(account, index) in controlView.bank_accounts"
          :key="index"
          class="q-mt-md q-pa-md bg-grey-1"
        >
          <h3>Cuenta {{ index + 1 }}</h3>
          <div class="fields">
            <q-input
              v-model="account.bank"
              label="Banco"
              outlined
              stack-label
              maxlength="100"
              :disable="busy || inherited"
            />
            <q-input
              v-model="account.holder"
              label="Titular"
              outlined
              stack-label
              maxlength="150"
              :disable="busy || inherited"
            />
            <q-input
              v-model="account.account"
              label="Número de cuenta"
              outlined
              stack-label
              maxlength="40"
              :disable="busy || inherited"
            />
            <q-input
              v-model="account.clabe"
              label="CLABE (18 dígitos)"
              outlined
              stack-label
              maxlength="18"
              inputmode="numeric"
              :disable="busy || inherited"
            />
          </div>
          <q-btn
            flat
            no-caps
            color="negative"
            icon="delete"
            :label="`Quitar cuenta ${index + 1}`"
            :disable="busy || inherited"
            @click="draft?.payment_control.bank_accounts.splice(index, 1)"
          />
        </div>
        <q-btn
          class="q-mt-md"
          outline
          no-caps
          icon="add"
          label="Agregar cuenta bancaria"
          :disable="busy || inherited || controlView.bank_accounts.length >= 10"
          @click="
            draft?.payment_control.bank_accounts.push({
              bank: '',
              holder: '',
              account: '',
              clabe: '',
            })
          "
        />
        <q-banner class="bg-grey-2 q-mt-md"
          >Los campos vacíos quedan pendientes. Guardar estos datos no autoriza el uso de un
          contrato definitivo ni modifica documentos emitidos.</q-banner
        >
        <q-btn
          class="q-mt-md"
          color="primary"
          label="Guardar configuración"
          :loading="busy"
          @click="save"
        /> </q-card-section
    ></q-card>
  </q-page>
</template>
<script setup lang="ts">
import { computed, ref, watch, onBeforeUnmount } from 'vue';
import { useRoute } from 'vue-router';
import FilterSelect from '../components/FilterSelect.vue';
import { useDocumentProfilesStore } from '../stores/document-profiles.store';
import {
  emptyPaymentControl,
  type DocumentProfile,
  type PaymentControlSettings,
} from '../services/document-profiles.service';
import { administrationError } from '../services/administration.service';
import { alerts } from '../services/alerts.service';
const store = useDocumentProfilesStore();
const route = useRoute();
const scope = ref(typeof route.query.sucursal === 'string' ? route.query.sucursal : 'general'),
  busy = ref(false),
  error = ref('');
const draft = ref<DocumentProfile | null>(null);
let disposed = false;
const options = computed(() => [
  { label: 'Empresa · Datos generales', value: 'general' },
  ...store.branches.map((b) => ({ label: b.name, value: b.id })),
]);
const inherited = computed(() => scope.value !== 'general' && draft.value?.use_general);
const controlView = computed(
  () =>
    (inherited.value ? store.general?.payment_control : draft.value?.payment_control) ??
    emptyPaymentControl(),
);
const controlPhones: Array<{
  key: Exclude<keyof PaymentControlSettings, 'bank_accounts'>;
  label: string;
}> = [
  { key: 'complaints_phone', label: 'Teléfono de quejas y sugerencias' },
  { key: 'advisor_phone', label: 'Teléfono del asesor' },
  { key: 'manager_phone', label: 'Teléfono de gerencia' },
  { key: 'regional_phone', label: 'Teléfono regional' },
];
const fields: { key: keyof DocumentProfile['fields']; label: string }[] = [
  { key: 'legal_address', label: 'Domicilio legal' },
  { key: 'representative_name', label: 'Nombre del representante' },
  { key: 'representative_position', label: 'Cargo del representante' },
  { key: 'payment_place', label: 'Lugar de pago' },
  { key: 'signing_place', label: 'Lugar habitual de firma' },
];
async function load() {
  busy.value = true;
  error.value = '';
  draft.value = null;
  try {
    await store.load(scope.value);
    if (!disposed && store.data)
      draft.value = {
        ...JSON.parse(JSON.stringify(store.data.profile)),
        payment_control: JSON.parse(
          JSON.stringify(store.data.profile.payment_control ?? emptyPaymentControl()),
        ),
      } as DocumentProfile;
  } catch (e) {
    if (!disposed) error.value = administrationError(e);
  } finally {
    if (!disposed) busy.value = false;
  }
}
async function save() {
  if (!draft.value || busy.value) return;
  busy.value = true;
  try {
    await store.save(draft.value);
    if (!disposed && store.data) {
      draft.value = {
        ...JSON.parse(JSON.stringify(store.data.profile)),
        payment_control: JSON.parse(
          JSON.stringify(store.data.profile.payment_control ?? emptyPaymentControl()),
        ),
      } as DocumentProfile;
      await alerts.success('Configuración guardada');
    }
  } catch (e) {
    if (!disposed) await alerts.error(administrationError(e));
  } finally {
    if (!disposed) busy.value = false;
  }
}
watch(scope, () => void load(), { immediate: true });
onBeforeUnmount(() => {
  disposed = true;
  store.clear();
});
</script>
<style scoped>
.profiles {
  max-width: 1000px;
  margin: auto;
}
h1 {
  font-size: 26px;
  line-height: 1.3;
  color: #811335;
}
h2 {
  font-size: 20px;
  line-height: 1.4;
}
.fields {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
  margin-top: 20px;
}
@media (max-width: 650px) {
  .fields {
    grid-template-columns: 1fr;
  }
}
</style>
