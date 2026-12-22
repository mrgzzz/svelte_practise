<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), onCreated } = $props();

  let vehicles = $state([]);
  let stations = $state([]);

  let vehicle_id = $state('');
  let work_type = $state('');
  let repair_date = $state('');
  let cost = $state(0);
  let status = $state('Запланирован');
  let station_id = $state('');

  $effect(() => {
    if (open) {
      if (vehicles.length === 0)
        api.getVehicles().then(l => vehicles = l).catch(console.error);
      if (stations.length === 0)
        api.getServiceStations().then(l => stations = l).catch(console.error);
    }
  });

  async function saveRepair() {
    if (!vehicle_id || !work_type || !repair_date) {
      alert('Заполните обязательные поля (ТС, тип работ, дата)');
      return;
    }
    try {
      await api.createRepair({
        vehicle_id: Number(vehicle_id),
        work_type,
        repair_date,
        cost: Number(cost),
        status,
        station_id: station_id ? Number(station_id) : null,
      });
      open = false;
      onCreated?.();
    } catch (e) {
      console.error('createRepair:', e);
      alert('Ошибка сохранения: ' + e.message);
    }
  }
</script>

<Modal bind:open title='Создание записи ремонта'>
  <div class="modalCreateRepair-text">
    <label>ТС
      <select bind:value={vehicle_id}>
        <option value="">Выберите</option>
        {#each vehicles as v (v.id)}
          <option value={v.id}>{v.name}</option>
        {/each}
      </select>
    </label>
    <label>Тип работ
      <input type="text" bind:value={work_type} placeholder="Замена масла">
    </label>
    <label>Дата
      <input type="date" bind:value={repair_date}>
    </label>
    <label>Стоимость
      <input type="number" bind:value={cost} min="0">
    </label>
    <label>Статус
      <select bind:value={status}>
        <option value="Запланирован">Запланирован</option>
        <option value="В работе">В работе</option>
        <option value="Завершён">Завершён</option>
      </select>
    </label>
    <label>СТО
      <select bind:value={station_id}>
        <option value="">Не выбрано</option>
        {#each stations as s (s.id)}
          <option value={s.id}>{s.name} — {s.address}</option>
        {/each}
      </select>
    </label>
  </div>
  <div class="modalCreateRepair-buttons">
    <button onclick={saveRepair}>Сохранить</button>
    <button onclick={() => open = false}>Отмена</button>
  </div>
</Modal>