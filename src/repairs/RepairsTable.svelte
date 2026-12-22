<script>
  import { searchQuery } from '../lib/stores.js';

  let { repairs = [], brand = '', statuss = '', onOpenRepairs } = $props();

  let filteredRepairs = $derived(
    repairs.filter(r => {
      const matchBrand = !brand ||
        (r.brand ?? '').toLowerCase().includes(brand.toLowerCase());

      const matchStatus = !statuss ||
        (r.status ?? '').toLowerCase().includes(statuss.toLowerCase());

      const q = $searchQuery.trim().toLowerCase();
      const matchSearch = !q ||
        `${r.vehicle ?? ''} ${r.work ?? ''} ${r.date ?? ''} ${r.cost ?? ''} ${r.status ?? ''}`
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
  <table id="repairs-table">
    <thead>
      <tr>
        <th>ID</th>
        <th>ТС</th>
        <th>Тип работ</th>
        <th>Дата</th>
        <th>Стоимость</th>
        <th>Статус</th>
        <th>Действие</th>
      </tr>
    </thead>
    <tbody>
      {#each filteredRepairs as r (r.id)}
        <tr>
          <td>{r.id}</td>
          <td>{r.vehicle}</td>
          <td>{r.work}</td>
          <td>{formatDate(r.date)}</td>
          <td>{Number(r.cost).toLocaleString('ru-RU')} ₽</td>
          <td>{r.status}</td>
          <td><button onclick={() => onOpenRepairs(r)}>Открыть</button></td>
        </tr>
      {/each}

      {#if filteredRepairs.length === 0}
        <tr>
          <td colspan="7" style="text-align:center; color:#888;">Ничего не найдено</td>
        </tr>
      {/if}
    </tbody>
  </table>
</div>