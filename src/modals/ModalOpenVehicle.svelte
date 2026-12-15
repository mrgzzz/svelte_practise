<script>
  import Modal from '../components/Modal.svelte';

  let { open = $bindable(false) } = $props();
  let isEditing = $state(false);

  let vehicle = $state({
    brand: 'Toyota',
    model: 'Celica',
    year: '1995',
    color: 'Красный',
    category: 'B',
    status: 'В работе'
  });

  $effect(() => {
    if (open) isEditing = false;
  });

  function startEdit() {
    isEditing = true;
  }

  function cancelEdit() {
    isEditing = false;
  }

  function saveVehicle() {
    console.log('Сохранено:', vehicle);
    isEditing = false;

  }
</script>

<Modal bind:open title="Запись ТС">
  <div class="modal-text-n-image">
    <img src="/images/celica.jpg" alt="Toyota Celica">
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
    </div>
  </div>

  <div class="modal-buttons">
    {#if !isEditing}
      <button onclick={saveVehicle}>Сохранить</button>
      <button onclick={startEdit}>Изменить</button>
    {:else}
      <button onclick={saveVehicle}>Сохранить изменения</button>
      <button onclick={cancelEdit}>Отмена</button>
    {/if}
  </div>
</Modal>