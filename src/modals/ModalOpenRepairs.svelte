<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), repair = $bindable(null), onSaved } = $props();
  let isEditing = $state(false);

  let stations = $state([]);

  $effect(() => {
    if (open) isEditing = false;
  });

  $effect(() => {
    if (open && stations.length === 0) {
      api.getServiceStations().then(l => stations = l).catch(console.error);
    }
  });

  function startEdit() { isEditing = true; }
  function cancelEdit() { isEditing = false; }

  async function saveRepair() {
    try {
      await api.updateRepair(repair.id, {
        vehicle_id: repair.vehicle_id,
        work_type: repair.work,
        repair_date: repair.date,
        cost: Number(repair.cost),
        status: repair.status,
        station_id: repair.station_id ? Number(repair.station_id) : null,
      });
      isEditing = false;
      onSaved?.();
    } catch (e) {
      console.error('updateRepair:', e);
      alert('Ошибка сохранения: ' + e.message);
    }
  }
</script>

<Modal bind:open title="Запись ремонта">
  {#if repair}
    <div class="modalRepair">
      <label>Транспортное средство:
        <input type="text" bind:value={repair.vehicle} disabled />
      </label>
      <label>Тип работ:
        <input type="text" bind:value={repair.work} disabled={!isEditing} />
      </label>
      <label>Дата:
        <input type="text" bind:value={repair.date} disabled={!isEditing} />
      </label>
      <label>Стоимость:
        <input type="text" bind:value={repair.cost} disabled={!isEditing} />
      </label>
      <label>Статус:
        <input type="text" bind:value={repair.status} disabled={!isEditing} />
      </label>

      {#if !isEditing}
        <label>СТО:
          <input type="text" value={repair.station_name ?? '—'} disabled />
        </label>
      {:else}
        <label>СТО:
          <select bind:value={repair.station_id}>
            <option value="">Не выбрано</option>
            {#each stations as s (s.id)}
              <option value={s.id}>{s.name} — {s.address}</option>
            {/each}
          </select>
        </label>
      {/if}
    </div>

    <div class="modal-buttons">
      {#if !isEditing}
        <button onclick={startEdit}>Изменить</button>
        <button onclick={() => open = false}>Закрыть</button>
      {:else}
        <button onclick={saveRepair}>Сохранить изменения</button>
        <button onclick={cancelEdit}>Отмена</button>
      {/if}
    </div>
  {/if}
</Modal>