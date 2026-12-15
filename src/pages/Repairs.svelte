<script>
  import RepairsFilters from '../repairs/RepairsFilters.svelte';
  import RepairsTable from '../repairs/RepairsTable.svelte';
  import ModalCreateRepair from '../modals/ModalCreateRepair.svelte';
  import ModalOpenRepairs from '../modals/ModalOpenRepairs.svelte';

  let isCreateRepairOpen = $state(false);
  let isOpenRepair = $state(false);
  let selectedRepair = $state(null);

  let repairs = $state([
    { id: 1, vehicle: 'Toyota celica', brand: 'toyota', work: 'Замена масла', date: '18.11.2026', cost: '3 500 ₽', status: 'Завершён' },
    { id: 2, vehicle: 'Ford Focus', brand: 'ford', work: 'Тормозные колодки', date: '4.12.2026', cost: '7 200 ₽', status: 'В работе' }
  ]);

  let brand = $state('');
  let statuss = $state('');
</script>

<section id="repairs" class="page">
  <h1>Ремонты</h1>
  <p>Учёт ремонтных работ и обслуживания</p>

  <div class="knopochka">
    <button onclick={() => isCreateRepairOpen = true}>Создать</button>
  </div>
  <ModalCreateRepair bind:open={isCreateRepairOpen} />

  <RepairsFilters bind:brand bind:statuss />

  <RepairsTable
    {repairs}
    {brand}
    {statuss}
    onOpenRepairs={(r) => { selectedRepair = r; isOpenRepair = true; }}
  />

  <ModalOpenRepairs bind:open={isOpenRepair} repair={selectedRepair} />
</section>