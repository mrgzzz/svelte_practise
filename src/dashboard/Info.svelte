<script>
  import { onMount } from 'svelte';
  import ModalCalendar from '../modals/ModalCalendar.svelte';
  import { api } from '../lib/api.js';

  let isCalendarOpen = $state(false);
  let stats = $state({ in_trips: 0, in_repair: 0, repair_cost: 0 });

  let today = new Date();
  const dayMonth = today.toLocaleDateString('ru-RU', { day: 'numeric', month: 'long' });

  async function loadStats(from, to) {
    try {
      stats = await api.getStats(from, to);
    } catch (e) {
      console.error('getStats:', e);
    }
  }

  onMount(() => loadStats());
</script>

<div class="info">
  <div class="repair">
    <h3>В рейсах</h3>
    <p>{stats.in_trips}</p>
  </div>
  <div class="repair">
    <h3>В ремонте</h3>
    <p>{stats.in_repair}</p>
  </div>
  <div class="repair">
    <div class="strlch">
      <h3>Затрачено на ТО</h3>
      <button onclick={() => isCalendarOpen = true} id="btnstrl">{dayMonth}</button>
    </div>
    <p>{Number(stats.repair_cost).toLocaleString('ru-RU')} ₽</p>
  </div>
</div>

<ModalCalendar bind:open={isCalendarOpen} onApply={(from, to) => loadStats(from, to)} />