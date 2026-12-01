<template>
  <aside v-if="available" class="app-update-notice" role="status" aria-live="polite">
    <q-icon name="system_update_alt" size="24px" />
    <div>
      <strong>Hay una nueva versión disponible</strong>
      <p>
        Termina o guarda tu captura antes de actualizar. La página no se recargará automáticamente.
      </p>
    </div>
    <q-btn color="primary" no-caps label="Cargar nueva versión" @click="reload" />
  </aside>
</template>
<script setup lang="ts">
import { onMounted, onBeforeUnmount, ref } from 'vue';
import { deployedAppChanged } from '../services/app-update.service';
const available = ref(false);
let checking = false,
  timer: ReturnType<typeof setInterval> | undefined;
async function check() {
  if (checking || available.value || document.visibilityState === 'hidden') return;
  checking = true;
  try {
    available.value = await deployedAppChanged();
  } catch {
    /* An offline or failed check must never interrupt a collection. */
  } finally {
    checking = false;
  }
}
const onFocus = () => {
  void check();
};
function reload() {
  const url = new URL(location.href);
  url.searchParams.set('version', String(Date.now()));
  location.replace(url.href);
}
onMounted(() => {
  if (import.meta.env.DEV || !/^https?:$/.test(location.protocol)) return;
  void check();
  timer = setInterval(() => void check(), 5 * 60 * 1000);
  window.addEventListener('focus', onFocus);
});
onBeforeUnmount(() => {
  if (timer) clearInterval(timer);
  window.removeEventListener('focus', onFocus);
});
</script>
<style scoped>
.app-update-notice {
  position: fixed;
  bottom: 18px;
  right: 18px;
  z-index: 5900;
  display: flex;
  align-items: center;
  gap: 14px;
  max-width: 650px;
  padding: 16px;
  background: #fff8e6;
  color: #252936;
  border: 1px solid #b99457;
  border-radius: 12px;
  box-shadow: 0 6px 24px #0002;
}
p {
  margin: 4px 0 0;
  font-size: 13px;
}
@media (max-width: 650px) {
  .app-update-notice {
    left: 12px;
    right: 12px;
    bottom: 12px;
    flex-wrap: wrap;
  }
}
@media print {
  .app-update-notice {
    display: none !important;
  }
}
</style>
