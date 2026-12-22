<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), vehicle = $bindable(null), onSaved } = $props();
  let isEditing = $state(false);

  let parkingLots = $state([]);
  let serviceStations = $state([]);

  $effect(() => {
    if (open) isEditing = false;
  });

  $effect(() => {
    if (open) {
      if (parkingLots.length === 0)
        api.getParkingLots().then(l => parkingLots = l).catch(console.error);
      if (serviceStations.length === 0)
        api.getServiceStations().then(l => serviceStations = l).catch(console.error);
    }
  });

  function startEdit() { isEditing = true; }
  function cancelEdit() { isEditing = false; }

  async function saveVehicle() {
    try {
      await api.updateVehicle(vehicle.id, {
        brand: vehicle.brand,
        model: vehicle.model,
        year: vehicle.year ? Number(vehicle.year) : null,
        color: vehicle.color,
        category: vehicle.category,
        status: vehicle.status,
        photo_url: vehicle.photo_url,
        location_type: vehicle.status === 'В рейсе' ? null : (vehicle.location_type || null),
        location_id:   vehicle.status === 'В рейсе' || !vehicle.location_type || !vehicle.location_id
                        ? null : Number(vehicle.location_id),
      });
      isEditing = false;
      onSaved?.();
    } catch (e) {
      console.error('updateVehicle:', e);
    }
  }
</script>

<Modal bind:open title="Запись ТС">
  {#if vehicle}
    <div class="modal-text-n-image">
      <img src={vehicle.photo_url || '/images/placeholder.png'} alt="{vehicle.brand} {vehicle.model}">
      <div class="modal-text">
        <label>Марка:
          <input type="text" bind:value={vehicle.brand} disabled={!isEditing} />
        </label>
        <label>Модель:
          <input type="text" bind:value={vehicle.model} disabled={!isEditing} />
        </label>
        <label>Год выпуска:
          <input type="text" bind:value={vehicle.year} disabled={!isEditing} />
        </label>
        <label>Цвет:
          <input type="text" bind:value={vehicle.color} disabled={!isEditing} />
        </label>
        <label>Категория:
          <input type="text" bind:value={vehicle.category} disabled={!isEditing} />
        </label>
        <label>Статус:
          <input type="text" bind:value={vehicle.status} disabled={!isEditing} />
        </label>

        {#if !isEditing}
          <label>Где находится:
            <input type="text" value={vehicle.location_name ?? '—'} disabled />
          </label>
        {:else if vehicle.status !== 'В рейсе'}
          <label>Где находится:
            <select bind:value={vehicle.location_type}>
              <option value="">Не задано</option>
              <option value="parking">Парковка</option>
              <option value="station">СТО</option>
            </select>
          </label>

          {#if vehicle.location_type === 'parking'}
            <label>Парковка:
              <select bind:value={vehicle.location_id}>
                <option value="">Выберите</option>
                {#each parkingLots as p (p.id)}
                  <option value={p.id}>{p.name} — {p.address}</option>
                {/each}
              </select>
            </label>
          {:else if vehicle.location_type === 'station'}
            <label>СТО:
              <select bind:value={vehicle.location_id}>
                <option value="">Выберите</option>
                {#each serviceStations as s (s.id)}
                  <option value={s.id}>{s.name} — {s.address}</option>
                {/each}
              </select>
            </label>
          {/if}
        {/if}
      </div>
    </div>

    <div class="modal-buttons">
      {#if !isEditing}
        <button onclick={startEdit}>Изменить</button>
        <button onclick={() => open = false}>Закрыть</button>
      {:else}
        <button onclick={saveVehicle}>Сохранить изменения</button>
        <button onclick={cancelEdit}>Отмена</button>
      {/if}
    </div>
  {/if}
</Modal>