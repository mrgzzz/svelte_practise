<script>
  let { brand = $bindable(''), statuss = $bindable('') } = $props();
</script>

<div class="filters">
  <div class="filter-item">
    <label for="repair-filter-brand">Наименование:</label>
    <select id="repair-filter-brand" bind:value={brand}>
      <option value="">Все</option>
      <option value="toyota">Toyota</option>
      <option value="ford">Ford</option>
      <option value="газ">Газ</option>
    </select>
  </div>
  <div class="filter-item">
    <label for="repair-filter-status">Статус:</label>
    <select id="repair-filter-status" bind:value={statuss}>
      <option value="">Все</option>
      <option value="заверш">Завершён</option>
      <option value="работ">В работе</option>
      <option value="заплан">Запланирован</option>
    </select>
  </div>
</div>