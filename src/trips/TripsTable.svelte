<script>
  import { searchQuery } from '../lib/stores.js';

  let { trips = [], brand = '', statuss = '', onOpenTrips } = $props();

  let filteredTrips = $derived(
    trips.filter(t => {
      const matchBrand = !brand ||
        (t.brand ?? '').toLowerCase().includes(brand.toLowerCase());

      const matchStatus = !statuss ||
        (t.status ?? '').toLowerCase().includes(statuss.toLowerCase());

      const q = $searchQuery.trim().toLowerCase();
      const matchSearch = !q ||
        `${t.name ?? ''} ${t.driver ?? ''} ${t.trip ?? ''} ${t.date ?? ''} ${t.status ?? ''}`
          .toLowerCase().includes(q);

      return matchBrand && matchStatus && matchSearch;
    })
  );

  function formatDate(iso) {
    if (!iso) return '';
    const d = new Date(iso);
    return isNaN(d) ? iso : d.toLocaleDateString('ru-RU');
  }
</script>

<div class="TC">
  <table id="trips-table">
    <thead>
      <tr>
        <th>ID</th>
        <th>Наименование</th>
        <th>Водитель</th>
        <th>Маршрут</th>
        <th>Дата</th>
        <th>Статус</th>
        <th>Действие</th>
      </tr>
    </thead>
    <tbody>
      {#each filteredTrips as t (t.id)}
        <tr>
          <td>{t.id}</td>
          <td>{t.name}</td>
          <td>{t.driver}</td>
          <td>{t.trip}</td>
          <td>{formatDate(t.date)}</td>
          <td>{t.status}</td>
          <td><button onclick={() => onOpenTrips(t)}>Открыть</button></td>
        </tr>
      {/each}

      {#if filteredTrips.length === 0}
        <tr>
          <td colspan="7" style="text-align:center; color:#888;">Ничего не найдено</td>
        </tr>
      {/if}
    </tbody>
  </table>
</div>