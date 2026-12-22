<template>
  <q-page class="intake-page">
    <div class="intake-heading">
      <div>
        <p class="eyebrow">CAJA · COBROS</p>
        <h1>{{ loan?.folio ?? 'Cobro de crédito' }}</h1>
        <p>{{ loan?.team?.name }} · {{ loan?.branch?.name }}</p>
      </div>
      <div class="q-gutter-sm">
        <q-btn
          v-if="loan && ['entregado', 'pagado'].includes(loan.status)"
          outline
          color="primary"
          no-caps
          icon="account_balance_wallet"
          label="Estado de cuenta"
          :to="`/creditos/${loan.id}/estado-de-cuenta`"
        />
        <q-btn v-if="loan" flat no-caps label="Garantía" :to="`/creditos/${loan.id}/garantia`" />
        <q-btn flat no-caps icon="arrow_back" label="Cobros" to="/cobros" />
      </div>
    </div>
    <q-linear-progress v-if="loading" indeterminate />
    <q-banner v-if="error" rounded class="bg-red-1 text-negative q-mb-md">{{ error }}</q-banner>
    <template v-if="data && loan">
      <div class="summary-grid q-mb-lg">
        <q-card v-for="card in summary" :key="card.label" flat bordered class="intake-card"
          ><q-card-section
            ><p class="eyebrow">{{ card.label }}</p>
            <h2 :class="card.warning ? 'text-negative' : 'text-primary'">
              {{ money(card.value) }}
            </h2></q-card-section
          ></q-card
        >
      </div>
      <q-card flat bordered class="intake-card q-mb-lg"
        ><q-card-section
          ><h2>Saldo por integrante</h2>
          <p>
            Al {{ data.as_of }}. Lo exigible incluye las cuotas de hoy; el atraso empieza al día
            siguiente del vencimiento.
          </p>
          <div class="scroll">
            <table class="collection-table">
              <thead>
                <tr>
                  <th>Integrante</th>
                  <th>Cuotas pendientes</th>
                  <th>Mora pendiente</th>
                  <th>Mora cobrada</th>
                  <th>Saldo total</th>
                  <th>Exigible hoy</th>
                  <th>Atraso</th>
                  <th>Días de atraso</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="member in data.members" :key="member.client_id">
                  <td>
                    {{ member.name }}<br /><small>{{ member.folio }}</small>
                  </td>
                  <td>{{ money(member.installment_balance ?? member.balance) }}</td>
                  <td>{{ money(member.late_fee_balance ?? '0.00') }}</td>
                  <td>{{ money(member.late_fee_paid ?? '0.00') }}</td>
                  <td>{{ money(member.balance) }}</td>
                  <td>{{ money(member.due) }}</td>
                  <td :class="member.days_overdue ? 'text-negative' : ''">
                    {{ money(member.overdue) }}
                  </td>
                  <td>{{ member.days_overdue }}</td>
                </tr>
              </tbody>
            </table>
          </div></q-card-section
        ></q-card
      >
      <q-card
        v-if="data.status === 'entregado' && auth.can('credit.collect')"
        flat
        bordered
        class="intake-card q-mb-lg"
        ><q-card-section
          ><h2>Registrar pago recibido</h2>
          <q-banner rounded class="bg-grey-2 q-mb-lg"
            >Captura la cuota y la mora recibida por cada integrante. Las cuotas se aplican desde la
            más antigua. La mora se identifica por separado en el comprobante y en el control de
            cada clienta, sin incorporarse al corte ordinario.</q-banner
          >
          <section class="q-mb-lg" aria-label="Configuración de impresión del cobro">
            <FilterSelect
              :model-value="printSettings.format"
              :options="receiptPrintFormats"
              emit-value
              map-options
              outlined
              label="Formato del comprobante"
              :disable="busy || !!pending"
              @update:model-value="printSettings.setFormat"
            />
            <p>
              Al confirmar el cobro se abrirá el diálogo para elegir la impresora. El formato se
              recuerda en este dispositivo.
            </p>
            <q-btn
              outline
              no-caps
              color="primary"
              icon="print"
              label="Seleccionar impresora / reimprimir último comprobante"
              :disable="!lastReceiptId || busy || !!pending || printing"
              @click="reprintLast"
            />
            <q-banner v-if="printWarning" class="bg-amber-1 q-mt-md"
              >{{ printWarning }} El cobro ya está guardado; usa reimprimir sin registrar otro
              cobro.</q-banner
            >
            <q-btn
              v-if="lastReceiptId"
              flat
              no-caps
              label="Ver comprobante guardado"
              :to="`/comprobantes/${lastReceiptId}`"
            />
          </section>
          <q-banner v-if="staleCapture" rounded class="bg-orange-1 q-mb-md">
            El saldo cambió mientras consultabas el historial. Revisa tu captura antes de sustituir
            los importes por las sugerencias actuales.
            <template #action>
              <q-btn
                flat
                no-caps
                label="Actualizar importes"
                :disable="loading"
                @click="prepareContributions"
              />
            </template>
          </q-banner>
          <q-form @submit="submit"
            ><fieldset :disabled="busy || !!pending" class="payment-fields">
              <div class="form-grid">
                <q-input
                  :model-value="bank ? 'Depósito bancario' : 'Efectivo en sucursal'"
                  outlined
                  readonly
                  label="Modalidad autorizada"
                /><q-input
                  v-model="amount"
                  outlined
                  readonly
                  hint="Se calcula a partir de los importes por integrante."
                  label="Total por cobrar (MXN)"
                  inputmode="decimal"
                  maxlength="12"
                  :rules="[required]"
                />
                <template v-if="bank"
                  ><q-input
                    v-model="bankName"
                    outlined
                    label="Banco del depósito o transferencia"
                    maxlength="100"
                    :rules="[required]" /><q-input
                    v-model="bankReference"
                    outlined
                    label="Folio del ticket bancario"
                    maxlength="150"
                    :rules="[required]" /><q-input
                    v-model="depositedOn"
                    outlined
                    type="date"
                    stack-label
                    label="Fecha del depósito"
                    :rules="[required]"
                /></template>
              </div>
              <h3 class="text-subtitle1 text-weight-bold">Cobro por integrante</h3>
              <p>
                Modifica la cuota o la mora que se está cobrando. La mora calculada es una
                sugerencia: puedes cobrar un importe mayor o menor. Usa cero si no hay abono. La
                mora no cobrada queda pendiente y se controla por clienta fuera del corte ordinario.
              </p>
              <div v-for="row in contributions" :key="row.key" class="member-payment-row">
                <div>
                  <strong>{{ memberName(row.client_id) }}</strong>
                  <p class="text-caption">
                    Cuota semanal: {{ money(memberBalance(row.client_id)?.weekly_payment) }} ·
                    Cuotas exigibles:
                    {{
                      money(
                        memberBalance(row.client_id)?.installment_due ??
                          memberBalance(row.client_id)?.due,
                      )
                    }}
                    · Mora calculada:
                    {{ money(memberBalance(row.client_id)?.late_fee_balance ?? '0.00') }}
                  </p>
                </div>
                <q-input
                  v-model="row.amount"
                  outlined
                  stack-label
                  :label="`Importe de ${memberName(row.client_id)} (MXN)`"
                  inputmode="decimal"
                  maxlength="11"
                  :rules="[required]"
                />
                <q-input
                  v-model="row.late_fee_amount"
                  outlined
                  stack-label
                  :label="`Mora de ${memberName(row.client_id)} (MXN)`"
                  inputmode="decimal"
                  maxlength="11"
                  :rules="[required]"
                />
              </div>
              <div class="payment-totals q-my-md">
                <p>
                  Total de cuotas por cobrar: <strong>{{ money(quotaTotal) }}</strong>
                </p>
                <p>
                  Mora por cobrar: <strong>{{ money(feeTotal) }}</strong>
                </p>
                <p>
                  Total por cobrar: <strong>{{ money(distributed) }}</strong>
                </p>
              </div>
              <q-input
                v-model="notes"
                outlined
                type="textarea"
                label="Observaciones (opcional)"
                maxlength="2000"
                class="q-mt-md"
              />
            </fieldset>
            <q-btn
              v-if="!pending"
              color="primary"
              no-caps
              type="submit"
              label="Confirmar cobro"
              icon="payments"
              :loading="busy"
              :disable="loading || staleCapture"
              class="q-mt-md"
          /></q-form>
          <q-banner v-if="pending" class="bg-orange-1 q-mt-md"
            >La respuesta del cobro no se pudo confirmar. Conservamos la misma operación para que
            puedas reintentar sin duplicarla. No captures otro cobro para este dinero.<template
              #action
              ><q-btn
                flat
                no-caps
                label="Reintentar el mismo cobro"
                :loading="busy"
                @click="retry" /></template
          ></q-banner> </q-card-section
      ></q-card>
      <q-banner v-else-if="data.status === 'pagado'" rounded class="bg-green-1 q-mb-lg"
        >Crédito liquidado. Cuotas y cargos aplicables quedaron cubiertos.</q-banner
      >
      <q-card flat bordered class="intake-card"
        ><q-card-section
          ><h2>Historial de cobros</h2>
          <p>
            El registro es permanente. Abre un pago para consultar o imprimir su comprobante QR.
          </p>
          <p v-if="!data.payments.total" class="text-grey-7">
            Todavía no se han registrado pagos.
          </p></q-card-section
        >
        <q-list separator
          ><q-expansion-item
            v-for="payment in data.payments.data"
            :key="payment.id"
            :label="`${money(payment.amount)} · ${payment.method === 'bank_deposit' ? 'Depósito bancario' : 'Efectivo'} · ${payment.received_on}`"
            :caption="payment.actor_name"
            expand-separator
            ><q-card-section
              ><q-banner v-if="payment.reversal" class="bg-red-1 text-negative q-mb-md"
                >Pago revertido el {{ payment.reversal.reversed_on }} por
                {{ payment.reversal.actor_name }}: {{ payment.reversal.reason }}</q-banner
              >
              <p class="payment-id">Registro: {{ payment.id }}</p>
              <q-btn
                outline
                no-caps
                icon="qr_code_2"
                label="Ver comprobante QR"
                :to="`/comprobantes/${payment.id}`"
                class="q-mb-md"
              />
              <p v-if="payment.bank_reference">
                {{ payment.bank_name }} · Folio {{ payment.bank_reference }} · Depósito
                {{ payment.deposited_on }}
              </p>
              <p v-if="payment.notes">{{ payment.notes }}</p>
              <div class="scroll">
                <table class="collection-table">
                  <thead>
                    <tr>
                      <th>Integrante</th>
                      <th>Cuota</th>
                      <th>Vencimiento</th>
                      <th>Importe</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="(allocation, i) in payment.allocations" :key="i">
                      <td>{{ memberName(allocation.client_id) }}</td>
                      <td>
                        {{ allocation.kind === 'late_fee' ? 'Mora de cuota' : 'Cuota' }}
                        {{ allocation.number
                        }}<small v-if="allocation.charged_on">
                          · Cargo {{ allocation.charged_on }}</small
                        >
                      </td>
                      <td>{{ allocation.due_on }}</td>
                      <td>{{ money(allocation.amount) }}</td>
                    </tr>
                  </tbody>
                </table>
              </div></q-card-section
            ></q-expansion-item
          ></q-list
        >
        <q-card-actions align="center"
          ><q-pagination
            :model-value="data.payments.current_page"
            :max="data.payments.last_page"
            :max-pages="5"
            :disable="busy || loading || !!pending"
            @update:model-value="loadHistory"
        /></q-card-actions>
      </q-card>
    </template>
  </q-page>
</template>
<script setup lang="ts">
import { watch } from 'vue';
import FilterSelect from '../components/FilterSelect.vue';
import { useReceiptPrintStore } from '../stores/receipt-print.store';
import { receiptPrintFormats } from '../services/receipt-print.service';
import { openDocumentPrintWindow } from '../services/document-print.service';
import { printSavedPayment } from '../services/payment-receipt-print.service';
import { computed, onMounted, onUnmounted, ref } from 'vue';
import { storeToRefs } from 'pinia';
import { onBeforeRouteLeave, useRoute } from 'vue-router';
import { isAxiosError } from 'axios';
import { creditService, type CreditApplication } from '../services/credit.service';
import { type CollectionInput } from '../services/collections.service';
import { useAuthStore } from '../stores/auth.store';
import { useCollectionsStore } from '../stores/collections.store';
import { administrationError } from '../services/administration.service';
import { alerts } from '../services/alerts.service';
import { cents, decimal, money } from '../domain/credit-calculation';
const printSettings = useReceiptPrintStore();
const lastReceiptId = ref(''),
  printWarning = ref(''),
  printing = ref(false);
let printTarget: Window | null = null;
function reservePrintWindow() {
  printWarning.value = '';
  try {
    printTarget = openDocumentPrintWindow();
  } catch (e) {
    printTarget = null;
    printWarning.value = e instanceof Error ? e.message : 'No se pudo abrir la impresión.';
  }
}
async function printLast() {
  const target = printTarget;
  printTarget = null;
  if (!target || !lastReceiptId.value) return;
  printing.value = true;
  try {
    await printSavedPayment(target, lastReceiptId.value, printSettings.format);
  } catch (e) {
    target.close();
    printWarning.value = e instanceof Error ? e.message : 'No se pudo imprimir.';
  } finally {
    printing.value = false;
  }
}
async function reprintLast() {
  if (!lastReceiptId.value || printing.value) return;
  reservePrintWindow();
  await printLast();
}
const id = String((useRoute().params as { id: string }).id);
const auth = useAuthStore();
const store = useCollectionsStore(),
  { data } = storeToRefs(store);
const loan = ref<CreditApplication | null>(null),
  loading = ref(false),
  busy = ref(false),
  error = ref('');
const amount = ref(''),
  bankName = ref(''),
  bankReference = ref(''),
  depositedOn = ref(''),
  notes = ref('');
const contributions = ref<
  Array<{ key: string; client_id: string; amount: string; late_fee_amount: string }>
>([]);
const captureBaseline = ref('');
const captureVersion = ref('');
const staleCapture = computed(() => captureVersion.value !== data.value?.balance_version);
const pending = ref<CollectionInput | null>(null);
const bank = computed(() =>
  ['bank_deposit', 'bank_transfer'].includes(loan.value?.repayment_method ?? ''),
);
const required = (v: string) => !!v?.trim() || 'Completa este campo';
const memberBalance = (id: string) => data.value?.members.find((member) => member.client_id === id);
const memberName = (clientId: string) =>
  data.value?.members.find((m) => m.client_id === clientId)?.name ?? clientId;
const quotaTotal = computed(() => {
  try {
    return decimal(contributions.value.reduce((sum, row) => sum + cents(row.amount), 0n));
  } catch {
    return null;
  }
});
const feeTotal = computed(() => {
  try {
    return decimal(contributions.value.reduce((sum, row) => sum + cents(row.late_fee_amount), 0n));
  } catch {
    return null;
  }
});
const distributed = computed(() =>
  quotaTotal.value !== null && feeTotal.value !== null
    ? decimal(cents(quotaTotal.value) + cents(feeTotal.value))
    : null,
);
const captureState = () =>
  JSON.stringify([
    contributions.value.map((row) => [row.client_id, row.amount, row.late_fee_amount]),
    bankReference.value,
    bankName.value,
    depositedOn.value,
    notes.value,
  ]);
const dirty = computed(() => !!captureBaseline.value && captureState() !== captureBaseline.value);
watch(distributed, (value) => {
  amount.value = value ?? '';
});
function prepareContributions() {
  captureVersion.value = data.value?.balance_version ?? '';
  contributions.value = (data.value?.members ?? [])
    .filter((member) => cents(member.balance) > 0n)
    .map((member) => ({
      key: crypto.randomUUID(),
      client_id: member.client_id,
      late_fee_amount: member.late_fee_balance ?? '0.00',
      amount:
        member.suggested_payment ??
        (cents(member.due) > 0n
          ? (member.installment_due ?? member.due)
          : (member.weekly_payment ?? '0.00')),
    }));
  amount.value = distributed.value ?? '';
  captureBaseline.value = captureState();
}
const summary = computed(() =>
  [
    { label: 'Saldo total', field: 'balance' as const },
    { label: 'Exigible al día de hoy', field: 'due' as const },
    { label: 'Vencido', field: 'overdue' as const },
  ].map((c) => ({
    label: c.label,
    value: decimal((data.value?.members ?? []).reduce((sum, m) => sum + cents(m[c.field]), 0n)),
    warning: c.field === 'overdue',
  })),
);
async function loadHistory(page: number) {
  loading.value = true;
  try {
    await store.load(id, page);
    if (staleCapture.value && !dirty.value) prepareContributions();
    error.value = '';
  } catch (e) {
    error.value = administrationError(e);
  } finally {
    loading.value = false;
  }
}
async function submit() {
  if (loading.value || busy.value || pending.value || !data.value || staleCapture.value) return;
  try {
    if (
      cents(amount.value) <= 0n ||
      distributed.value === null ||
      cents(amount.value) !== cents(distributed.value)
    )
      throw Error(
        'Revisa los importes de cuotas y mora. El total por cobrar debe ser mayor a cero.',
      );
    for (const row of contributions.value) {
      const member = memberBalance(row.client_id);
      if (!member || cents(row.amount) > cents(member.installment_balance ?? member.balance))
        throw Error('El importe supera el saldo de cuotas de una integrante.');
    }
    busy.value = true;
    if (
      !(await alerts.confirm(
        'Confirmar pago recibido',
        `${money(amount.value)} en ${bank.value ? 'depósito bancario' : 'efectivo'}. Las cuotas se aplicarán desde la más antigua; la mora se registrará por separado. Cuotas: ${money(quotaTotal.value)}. Mora: ${money(feeTotal.value)}, fuera del corte ordinario. Este registro no se puede editar.`,
        'Sí, registrar cobro',
        reservePrintWindow,
      ))
    )
      return;
    pending.value = {
      id: crypto.randomUUID(),
      balance_version: captureVersion.value,
      amount: decimal(cents(amount.value)),
      method: bank.value ? 'bank_deposit' : 'cash_branch',
      bank_name: bank.value ? bankName.value.trim() : null,
      bank_reference: bank.value ? bankReference.value.trim() : null,
      deposited_on: bank.value ? depositedOn.value : null,
      notes: notes.value.trim() || null,
      member_payments: contributions.value
        .filter((row) => cents(row.amount) > 0n || cents(row.late_fee_amount) > 0n)
        .map((row) => ({
          client_id: row.client_id,
          amount: decimal(cents(row.amount)),
          late_fee_amount: decimal(cents(row.late_fee_amount)),
        })),
    };
    await savePending();
  } catch (e) {
    await alerts.error(e instanceof Error ? e.message : administrationError(e));
  } finally {
    busy.value = false;
  }
}
async function savePending() {
  if (!pending.value) return;
  try {
    const receiptId = pending.value.id;
    await store.save(id, pending.value);
    lastReceiptId.value = receiptId;
    pending.value = null;
    amount.value = '';
    bankReference.value = '';
    bankName.value = '';
    depositedOn.value = '';
    notes.value = '';
    prepareContributions();
    error.value = '';
    await printLast();
    await alerts.success('Cobro registrado; comprobante disponible para imprimir');
  } catch (e) {
    printTarget?.close();
    printTarget = null;
    error.value = administrationError(e);
    if (
      isAxiosError(e) &&
      e.response &&
      [401, 403, 404, 409, 422, 429].includes(e.response.status)
    ) {
      pending.value = null;
      if (e.response.status === 409) {
        await store.load(id);
        prepareContributions();
      }
    }
    await alerts.error(error.value);
  }
}
async function retry() {
  if (busy.value) return;
  reservePrintWindow();
  busy.value = true;
  try {
    await savePending();
  } finally {
    busy.value = false;
  }
}
const beforeUnload = (e: BeforeUnloadEvent) => {
  if (dirty.value || busy.value || pending.value) {
    e.preventDefault();
    e.returnValue = '';
  }
};
onBeforeRouteLeave(
  async () =>
    !busy.value &&
    (!(dirty.value || pending.value) ||
      (await alerts.confirm(
        'Cobro sin confirmar',
        pending.value
          ? 'Hay un cobro con respuesta incierta. Si sales, revisa el historial antes de capturarlo otra vez.'
          : '¿Deseas descartar la captura y salir?',
        'Salir',
      ))),
);
onMounted(async () => {
  store.clear();
  window.addEventListener('beforeunload', beforeUnload);
  loading.value = true;
  try {
    loan.value = await creditService.get(id);
    await store.load(id);
    prepareContributions();
  } catch (e) {
    error.value = administrationError(e);
  } finally {
    loading.value = false;
  }
});
onUnmounted(() => {
  store.clear();
  window.removeEventListener('beforeunload', beforeUnload);
});
</script>
<style scoped>
.member-payment-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 180px 180px;
  gap: 16px;
  padding: 18px 0;
  border-bottom: 1px solid #eee;
  align-items: center;
}
.payment-totals {
  padding: 16px;
  background: #faf5f7;
  border-radius: 12px;
}
@media (max-width: 750px) {
  .member-payment-row {
    grid-template-columns: 1fr;
  }
}
.summary-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}
.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}
.contribution-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) 180px 44px;
  align-items: start;
  gap: 12px;
  margin-bottom: 12px;
}
.contribution-row--additional .contribution-member {
  grid-column: 1 / -1;
}
.payment-fields {
  border: 0;
  margin: 0;
  padding: 0;
  min-width: 0;
}
.payment-fields:disabled {
  pointer-events: none;
  opacity: 0.65;
}
.collection-table {
  width: 100%;
  min-width: 620px;
  border-collapse: collapse;
  text-align: left;
}
.collection-table td,
.collection-table th {
  padding: 14px;
  border-bottom: 1px solid #e5e7eb;
}
.collection-table th {
  color: #811335;
  background: #faf5f7;
}
.payment-id {
  overflow-wrap: anywhere;
  color: #626b7b;
}
@media (max-width: 900px) {
  .summary-grid,
  .form-grid,
  .contribution-row {
    grid-template-columns: 1fr;
  }
}
</style>
