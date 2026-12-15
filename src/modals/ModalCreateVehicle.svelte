<script>
    import Modal from '../components/Modal.svelte'
    let { open = $bindable(false) } = $props();

    let category = $state('B')
    let status = $state('В работе')

    function saveVehicle() {
      console.log('Сохранено');
      open = false;
    }
</script>

<Modal bind:open title='Создание записи ТС'>
    <div class="modalCreate-text-n-image"> 
      <div class="modalCreate-image">
        <input type="file">
        <img style="display: none;" alt="preview">
      </div>

      <div class="modalCreate-text">
      <label>Марка
        <input type="text" placeholder="Toyota">
      </label>
      <label>Модель
        <input type="text" placeholder="RAV4">
      </label>
      <label>Год выпуска
        <input type="text" placeholder="2026">
      </label>
      <label>Цвет
        <input type="text" placeholder="Белый">
      </label>
        <label>Категория
          <select bind:value={category}>
            <option value="B">B</option>
            <option value="C">C</option>
            <option value="D">D</option>
            <option value="E">E</option>
          </select>
        </label>
        <label>Статус
          <select bind:value={status}>
            <option value="В работе">В работе</option>
            <option value="В рейса">В рейсе</option>
            <option value="В ремонте">В ремонте</option>
          </select>
        </label>
      </div>
    </div>

    <div class="modalCreate-buttons">
      <button onclick={saveVehicle}>Сохранить</button>
      <button onclick={() => open = false}>Изменить</button>
    </div>
</Modal>