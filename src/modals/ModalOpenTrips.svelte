<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), trip = $bindable(null), onSaved } = $props();
  let isEditing = $state(false);

  $effect(() => {
    if (open) isEditing = false;
  });

  function startEdit() { isEditing = true; }
  function cancelEdit() { isEditing = false; }

  async function saveTrip() {
    try {
      await api.updateTrip(trip.id, {
        vehicle_id: trip.vehicle_id,
        driver_id: trip.driver_id,
        route: trip.trip,
        start_date: trip.date,
        status: trip.status,
      });
      isEditing = false;
      onSaved?.();
    } catch (e) {
      console.error('updateTrip:', e);
    }
  }
</script>

<Modal bind:open title="Запись рейса">
  {#if trip}
    <div class="modalTrips-text">
      <label>Наименование
        <input type="text" bind:value={trip.name} disabled />
      </label>
      <label>Водитель
        <input type="text" bind:value={trip.driver} disabled />
      </label>
      <label>Маршрут
        <input type="text" bind:value={trip.trip} disabled={!isEditing} />
      </label>
      <label>Дата
        <input type="text" bind:value={trip.date} disabled={!isEditing} />
      </label>
      <label>Статус
        <input type="text" bind:value={trip.status} disabled={!isEditing} />
      </label>
    </div>

    <div class="modalTrips-buttons">
      {#if !isEditing}
        <button onclick={startEdit}>Изменить</button>
        <button onclick={() => open = false}>Закрыть</button>
      {:else}
        <button onclick={saveTrip}>Сохранить изменения</button>
        <button onclick={cancelEdit}>Отмена</button>
      {/if}
    </div>
  {/if}
</Modal>