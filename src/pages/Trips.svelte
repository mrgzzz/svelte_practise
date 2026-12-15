<script>
  import TripsTable from '../trips/TripsTable.svelte';
  import ModalCreateTrip from '../trips/ModalCreateTrip.svelte';
  import ModalOpenTrips from '../modals/ModalOpenTrips.svelte';
  import TripsFilters from '../trips/TripsFilters.svelte';

  let isCreateTripOpen = $state(false);
  let isOpenTripModal = $state(false);
  let selectedTrip = $state(null);

  let trips = $state([
    { id: 1, name: 'Toyota celica', driver: 'Иванов И.И.', trip: 'Москва — Сургут', date: '12.11.2026', status: 'Завершён' },
    { id: 2, name: 'Ford Focus', driver: 'Петров П.П.', trip: 'Сургут — Когалым', date: '1.12.2026', status: 'Завершён' }
  ]);

  let brand = $state('');
  let statuss = $state('');
</script>

<section id="trips" class="page active">
  <h1>Рейсы</h1>
  <p>Учёт рейсов и маршрутов</p>

  <div class="knopochka">
    <button onclick={() => isCreateTripOpen = true}>Создать</button>
  </div>

  <TripsFilters bind:brand bind:statuss />

  <TripsTable
    {trips}
    {brand}
    {statuss}
    onOpenTrips={(t) => { selectedTrip = t; isOpenTripModal = true; }}
  />

  <ModalCreateTrip bind:open={isCreateTripOpen} />
  <ModalOpenTrips bind:open={isOpenTripModal} trip={selectedTrip} />
</section>