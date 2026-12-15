<script>
  import Modal from '../components/Modal.svelte'
  let { open = $bindable(false) } = $props();

  let status = $state('Запланирован')
  
  function saveRepair () {
    console.log('Сохранено');
    open = false;
  }

</script>

<Modal bind:open title='Создание записи ремонта'>

    <div class="modalCreateRepair-text">
      <label>ТС
        <select>
          <option value="">Выберите</option>
          <option value="Toyota celica">Toyota celica</option>
          <option value="Ford Focus">Ford Focus</option>
          <option value="Газ NEXT">Газ NEXT</option>
        </select>
      </label>
      <label>Тип работ
        <input type="text" placeholder="Замена масла">
      </label>
      <label>Дата
        <input type="date">
      </label>
      <label>Стоимость
        <input type="number" placeholder="3500" min="0">
      </label>
      <label>Статус
        <select>
          <option value="Запланирован">Запланирован</option>
          <option value="В работе">В работе</option>
          <option value="Завершён">Завершён</option>
        </select>
      </label>
    </div>         

  <div class="modalCreateRepair-buttons">
    <button>Сохранить</button>
    <button>Отмена</button>
  </div>
</Modal>