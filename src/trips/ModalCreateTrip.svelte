<script>
  import Modal from '../components/Modal.svelte';

  let { open = $bindable(false) } = $props();

  let route = $state('');
  let status = $state('Запланирован');

  function saveTrip() {
    console.log("Сохранено:", route, status);
    open = false; 
  }
</script>

<Modal bind:open title="Создание рейса">
  <div class="modalCreateTrips-text">
    <label>ТС
      <select>
        <option value="">Выберите</option>
        <option value="Toyota celica">Toyota celica</option>
        <option value="Ford Focus">Ford Focus</option>
      </select>
    </label>
    <label>Дата
        <input type="date">
    </label>
    <label>Время
        <input type="time">
    </label>
    <label>Маршрут
      <input type="text" bind:value={route} placeholder="Москва — Сургут">
    </label>
    <label>Статус
      <select bind:value={status}>
        <option value="Запланирован">Запланирован</option>
        <option value="В работе">В работе</option>
        <option value="Завершён">Завершён</option>
      </select>
    </label>
  </div>

  <div class="modalCreateTrips-buttons">
    <button onclick={saveTrip}>Сохранить</button>
    <button onclick={() => open = false}>Отмена</button>
  </div>
</Modal>