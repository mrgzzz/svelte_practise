<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), onCreated } = $props();

  let vehicles = $state([]);
  let vehicle_id = $state('');
  let work_type = $state('');
  let repair_date = $state('');
  let cost = $state(0);
  let status = $state('Запланирован');

  $effect(() => {
    if (open && vehicles.length === 0) {
      api.getVehicles().then(list => vehicles = list).catch(console.error);
    }
  });

  async function saveRepair() {
    try {
      await api.createRepair({
        vehicle_id: Number(vehicle_id),
        work_type,
        repair_date,
        cost: Number(cost),
        status,
      });
      open = false;
      onCreated?.();
    } catch (e) {
      console.error('createRepair:', e);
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
  </div>
  <div class="modalCreateRepair-buttons">
    <button onclick={saveRepair}>Сохранить</button>
    <button onclick={() => open = false}>Отмена</button>
  </div>
</Modal>