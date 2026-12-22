<script>
  import { onMount } from 'svelte';
  import TripsTable from '../trips/TripsTable.svelte';
  import ModalCreateTrip from '../trips/ModalCreateTrip.svelte';
  import ModalOpenTrips from '../modals/ModalOpenTrips.svelte';
  import TripsFilters from '../trips/TripsFilters.svelte';
  import { api } from '../lib/api.js';

  let isCreateTripOpen = $state(false);
  let isOpenTripModal = $state(false);
  let selectedTrip = $state(null);

  let trips = $state([]);
  let brand = $state('');
  let statuss = $state('');

  async function reloadTrips() {
    try {
      trips = await api.getTrips();
    } catch (e) {
      console.error('getTrips:', e);
    }
  }

  onMount(reloadTrips);
</script>

<section id="trips" class="page active">
  <h1>Рейсы</h1>
  <p>Учёт рейсов и маршрутов</p>

  <div class="knopochka">
    <button onclick={() => isCreateTripOpen = true}>Создать</button>
  </div>
  <ModalCreateTrip bind:open={isCreateTripOpen} onCreated={reloadTrips} />

  <TripsFilters bind:brand bind:statuss />

  <TripsTable
    {trips}
    {brand}
    {statuss}
    onOpenTrips={(t) => { selectedTrip = t; isOpenTripModal = true; }}
  />

  <ModalOpenTrips
    bind:open={isOpenTripModal}
    bind:trip={selectedTrip}
    onSaved={reloadTrips}
  />
</section>