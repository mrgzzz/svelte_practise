<script>
  let { trips = [], brand = '', statuss = '', onOpenTrips } = $props();

  const statusMap = {
    'заверш': 'заверш',
    'работ': 'работ',
    'заплан': 'запланир'
  };

  let filteredTrips = $derived(
    trips.filter(t => {
      const matchBrand = !brand || t.name.toLowerCase().includes(brand.toLowerCase());
      const matchStatus = !statuss ||
        t.status.toLowerCase().startsWith(statusMap[statuss] ?? statuss.toLowerCase());
      return matchBrand && matchStatus;
    })
  );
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
          <td>{t.date}</td>
          <td>{t.status}</td>
          <td><button onclick={() => onOpenTrips(t)}>Открыть</button></td>
        </tr>
      {/each}

      {#if filteredTrips.length === 0}
        <tr>
          <td colspan="7" style="text-align:center; color:#888;">
            Ничего не найдено
          </td>
        </tr>
      {/if}
    </tbody>
  </table>
</div>