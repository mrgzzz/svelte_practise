<script>
  import { searchQuery } from '../lib/stores.js';

  let { vehicles = [], onOpenVehicle, brand = '', category = '' } = $props();

  let filteredVehicles = $derived(
    vehicles.filter(v => {
      const matchBrand = !brand || (v.brand ?? '').toLowerCase() === brand.toLowerCase();
      const matchCategory = !category || (v.category ?? '').toLowerCase() === category.toLowerCase();

      const q = $searchQuery.trim().toLowerCase();
      const matchSearch = !q ||
        `${v.name} ${v.brand} ${v.category} ${v.location_name ?? ''}`.toLowerCase().includes(q);

      return matchBrand && matchCategory && matchSearch;
    })
  );
</script>

<div class="TC">
  <table id="vehicles-table">
    <thead>
      <tr>
        <th>ID</th>
        <th>Наименование</th>
        <th>Категория</th>
        <th>Местоположение</th>
        <th>Действие</th>
      </tr>
    </thead>
    <tbody>
      {#each filteredVehicles as v (v.id)}
        <tr>
          <td>{v.id}</td>
          <td>{v.name}</td>
          <td>{v.category}</td>
          <td title={v.location_address ?? ''}>{v.location_name ?? '—'}</td>
          <td><button onclick={() => onOpenVehicle(v)}>Открыть</button></td>
        </tr>
      {/each}

      {#if filteredVehicles.length === 0}
        <tr>
          <td colspan="5" style="text-align:center; color:#888;">Ничего не найдено</td>
        </tr>
      {/if}
    </tbody>
  </table>
</div>