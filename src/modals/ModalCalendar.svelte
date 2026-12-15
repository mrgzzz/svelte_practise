<script>
  import Modal from '../components/Modal.svelte'
  let { open = $bindable(false) } = $props();

  function saveCalendar() {
    console.log('Сохранено');
    open = false;
  }
</script>


<Modal bind:open title="Изменение даты и времени">
    <div class="calendar-modal-text-n-image">
      <div class="calendar-modal-text">
        <button>За месяц</button>
        <button>За 3 месяца</button>
        <button>За 6 месяцев</button>
        <button>За год</button>
      </div>
      <div class="calendar-input">
        <div class="calendar-row">
          <label for="date">Введите начало:</label>
          <input type="date" id="date-start">
          <input type="time" id="time-start">
        </div>
        <div class="calendar-row">
          <label for="time">Введите конец:</label>
          <input type="date" id="date-end">
          <input type="time" id="time-end">
        </div>
      </div>
    </div>
    <div class="calendar-modal-buttons">
      <button onclick={saveCalendar}>Сохранить</button>
    </div>
</Modal>