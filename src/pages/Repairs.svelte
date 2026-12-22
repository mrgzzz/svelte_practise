<script>
  import { onMount } from 'svelte';
  import RepairsFilters from '../repairs/RepairsFilters.svelte';
  import RepairsTable from '../repairs/RepairsTable.svelte';
  import ModalCreateRepair from '../modals/ModalCreateRepair.svelte';
  import ModalOpenRepairs from '../modals/ModalOpenRepairs.svelte';
  import { api } from '../lib/api.js';

  let isCreateRepairOpen = $state(false);
  let isOpenRepair = $state(false);
  let selectedRepair = $state(null);

  let repairs = $state([]);
  let brand = $state('');
  let statuss = $state('');

  async function reloadRepairs() {
    try {
      repairs = await api.getRepairs();
    } catch (e) {
      console.error('getRepairs:', e);
    }
  }

  onMount(reloadRepairs);
</script>

<section id="repairs" class="page">
  <h1>Ремонты</h1>
  <p>Учёт ремонтных работ и обслуживания</p>

  <div class="knopochka">
    <button onclick={() => isCreateRepairOpen = true}>Создать</button>
  </div>
  <ModalCreateRepair bind:open={isCreateRepairOpen} onCreated={reloadRepairs} />

  <RepairsFilters bind:brand bind:statuss />

  <RepairsTable
    {repairs}
    {brand}
    {statuss}
    onOpenRepairs={(r) => { selectedRepair = r; isOpenRepair = true; }}
  />

  <ModalOpenRepairs
    bind:open={isOpenRepair}
    bind:repair={selectedRepair}
    onSaved={reloadRepairs}
  />
</section>