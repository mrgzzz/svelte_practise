<script>
  let { brand = $bindable(''), category = $bindable('') } = $props();
</script>

<div class="filters">
  <div class="filter-item">
    <label for="filter-brand">Наименование:</label>
    <select id="filter-brand" bind:value={brand}>
      <option value="">Все</option>
      <option value="toyota">Toyota</option>
      <option value="ford">Ford</option>
      <option value="газ">Газ</option>
    </select>
  </div>

  <div class="filter-item">
    <label for="filter-category">Категория:</label>
    <select id="filter-category" bind:value={category}>
      <option value="">Все</option>
      <option value="b">B</option>
      <option value="c">C</option>
      <option value="d">D</option>
    </select>
  </div>
</div>