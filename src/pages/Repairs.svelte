<script>
  import RepairsFilters from '../repairs/RepairsFilters.svelte';
  import RepairsTable from '../repairs/RepairsTable.svelte';
  import ModalCreateRepair from '../modals/ModalCreateRepair.svelte';
  import ModalOpenRepairs from '../modals/ModalOpenRepairs.svelte';

  let isCreateRepairOpen = $state(false);
  let isOpenRepair = $state(false);
</script>

<section id="repairs" class="page">
  <h1>Ремонты</h1>
  <p>Учёт ремонтных работ и обслуживания</p>

  <div class="knopochka">

    <button onclick={() => isCreateRepairOpen = true}>Создать</button>
  </div>
  <ModalCreateRepair bind:open={isCreateRepairOpen} />

  <RepairsFilters />
  <RepairsTable onOpenRepairs={() => isOpenRepair = true}/>

  <ModalCreateRepair />
  <ModalOpenRepairs bind:open={isOpenRepair} />
</section>