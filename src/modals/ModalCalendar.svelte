<script>
  import Modal from '../components/Modal.svelte';

  let { open = $bindable(false), onApply } = $props();

  let from = $state('');
  let to = $state('');

  $effect(() => {
    if (open && !from && !to) {
      setRange(1);
    }
  });

  function setRange(months) {
    const end = new Date();
    const start = new Date();
    start.setMonth(start.getMonth() - months);
    from = start.toISOString().slice(0, 10);
    to   = end.toISOString().slice(0, 10);
  }

  function saveCalendar() {
    onApply?.(from, to);
    open = false;
  }
</script>

<Modal bind:open title="Изменение даты и времени">
  <div class="calendar-modal-text-n-image">
    <div class="calendar-modal-text">
      <button onclick={() => setRange(1)}>За месяц</button>
      <button onclick={() => setRange(3)}>За 3 месяца</button>
      <button onclick={() => setRange(6)}>За 6 месяцев</button>
      <button onclick={() => setRange(12)}>За год</button>
    </div>
    <div class="calendar-input">
      <div class="calendar-row">
        <label for="date-start">Введите начало:</label>
        <input type="date" id="date-start" bind:value={from}>
      </div>
      <div class="calendar-row">
        <label for="date-end">Введите конец:</label>
        <input type="date" id="date-end" bind:value={to}>
      </div>
    </div>
  </div>
  <div class="calendar-modal-buttons">
    <button onclick={saveCalendar}>Сохранить</button>
  </div>
</Modal>