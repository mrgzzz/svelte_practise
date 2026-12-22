<script>
  import Modal from '../components/Modal.svelte';
  import { api } from '../lib/api.js';

  let { open = $bindable(false), repair = $bindable(null), onSaved } = $props();
  let isEditing = $state(false);

  $effect(() => {
    if (open) isEditing = false;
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
      });
      isEditing = false;
      onSaved?.();
    } catch (e) {
      console.error('updateRepair:', e);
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