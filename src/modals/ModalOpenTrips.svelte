<script>
  import Modal from '../components/Modal.svelte';

  let { open = $bindable(false) } = $props();
  let isEditing = $state(false);

  let trips = $state({
    name: 'Toyota celica',
    driver: 'Иванов И.И.',
    trip: 'Москва — Сургут',
    date: '12.11.2026',
    status: 'Завершён'
  });

  $effect(() => {
    if (open) isEditing = false;
  });

  function startEdit() { isEditing = true; }
  function cancelEdit() { isEditing = false; }
  function saveTrips() {
    console.log('Сохранено:', trips);
    isEditing = false;
  }
</script>

<Modal bind:open title="Запись рейса">
  <div class="modalTrips-text">
    <label>Наименование
      <input type="text" bind:value={trips.name} disabled={!isEditing} />
    </label>
    <label>Водитель
      <input type="text" bind:value={trips.driver} disabled={!isEditing} />
    </label>
    <label>Маршрут
      <input type="text" bind:value={trips.trip} disabled={!isEditing} />
    </label>
    <label>Дата
      <input type="text" bind:value={trips.date} disabled={!isEditing} />
    </label>
    <label>Статус
      <input type="text" bind:value={trips.status} disabled={!isEditing} />
    </label>
  </div>

  <div class="modalTrips-buttons">
    {#if !isEditing}
      <button onclick={saveTrips}>Сохранить</button>
      <button onclick={startEdit}>Изменить</button>
    {:else}
      <button onclick={saveTrips}>Сохранить изменения</button>
      <button onclick={cancelEdit}>Отмена</button>
    {/if}
  </div>
</Modal>