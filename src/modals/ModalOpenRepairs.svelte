<script>
    import  Modal from '../components/Modal.svelte'

    let { open = $bindable(false) } = $props();
    let isEditing = $state(false);

    let repairs = $state({
        name: 'Toyota celica',
        type: 'Замена масла',
        date: '18.11.2026',
        price: '3500',
        status: 'Завершен'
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

    function saveRepairs() {
        console.log('Сохранено:', repairs);
        isEditing = false;
    }
</script>

<Modal bind:open title="Запись ремонта">
    <div class="modalRepair">
        <label>Транспортное средство:
            <input type="text" bind:value={repairs.name} disabled={!isEditing} />
        </label>
        <label>Тип работ:
            <input type="text" bind:value={repairs.type} disabled={!isEditing} />
        </label>
        <label>Дата:
            <input type="text" bind:value={repairs.date} disabled={!isEditing} />
        </label>
        <label>Стоимость:
            <input type="text" bind:value={repairs.price} disabled={!isEditing} />
        </label>
        <label>Статус:
            <input type="text" bind:value={repairs.status} disabled={!isEditing} />
        </label>
    </div>
    <div class="modal-buttons">
    {#if !isEditing}
      <button onclick={saveRepairs}>Сохранить</button>
      <button onclick={startEdit}>Изменить</button>
    {:else}
      <button onclick={saveRepairs}>Сохранить изменения</button>
      <button onclick={cancelEdit}>Отмена</button>
    {/if}
  </div>
</Modal>