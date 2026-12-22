<script>
  import Modal from '../components/Modal.svelte';

  let { open = $bindable(false), onCreated } = $props();

  let vehicles = $state([]);
  let drivers = $state([]);

  let form = $state({
    vehicle_id: '',
    driver_id: '',
    route: '',
    start_date: '',
    status: 'Запланирован'
  });

  $effect(async () => {
    if (!open) return;
    try {
      const [vRes, dRes] = await Promise.all([
        fetch('http://localhost:8000/api/vehicles/'),
        fetch('http://localhost:8000/api/drivers/')
      ]);
      vehicles = await vRes.json();
      drivers = await dRes.json();
    } catch (e) {
      console.error('Ошибка загрузки справочников:', e);
    }
  });

  async function saveTrip() {
    try {
      const res = await fetch('http://localhost:8000/api/trips/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          vehicle_id: Number(form.vehicle_id),
          driver_id: Number(form.driver_id),
          route: form.route,
          start_date: form.start_date,
          status: form.status
        })
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);

      onCreated?.();
      form = { vehicle_id: '', driver_id: '', route: '', start_date: '', status: 'Запланирован' };
      open = false;
    } catch (e) {
      console.error('Ошибка создания рейса:', e);
    }
  }
</script>

<Modal bind:open title="Создание рейса">
  <div class="modalCreateTrips-text">
    <label>ТС
      <select bind:value={form.vehicle_id}>
        <option value="">Выберите</option>
        {#each vehicles as v (v.id)}
          <option value={v.id}>{v.brand} {v.model}</option>
        {/each}
      </select>
    </label>

    <label>Водитель
      <select bind:value={form.driver_id}>
        <option value="">Выберите</option>
        {#each drivers as d (d.id)}
          <option value={d.id}>{d.full_name}</option>
        {/each}
      </select>
    </label>

    <label>Маршрут
      <input type="text" bind:value={form.route} placeholder="Москва — Сургут" />
    </label>

    <label>Дата
      <input type="date" bind:value={form.start_date} />
    </label>

    <label>Статус
      <select bind:value={form.status}>
        <option value="Запланирован">Запланирован</option>
        <option value="В работе">В работе</option>
        <option value="Завершён">Завершён</option>
      </select>
    </label>
  </div>

  <div class="modalCreateTrips-buttons">
    <button onclick={saveTrip}>Сохранить</button>
    <button onclick={() => open = false}>Отмена</button>
  </div>
</Modal>