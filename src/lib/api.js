const BASE = 'http://127.0.0.1:8000/api';

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
    body: options.body ? JSON.stringify(options.body) : undefined,
  });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return res.status === 204 ? null : res.json();
}

export const api = {
  getVehicles:   ()         => request('/vehicles'),
  createVehicle: (data)     => request('/vehicles', { method: 'POST', body: data }),
  updateVehicle: (id, data) => request(`/vehicles/${id}`, { method: 'PUT', body: data }),

  getRepairs:    ()         => request('/repairs'),
  createRepair:  (data)     => request('/repairs', { method: 'POST', body: data }),
  updateRepair:  (id, data) => request(`/repairs/${id}`, { method: 'PUT', body: data }),

  getTrips:      ()         => request('/trips'),
  createTrip:    (data)     => request('/trips', { method: 'POST', body: data }),
  updateTrip:    (id, data) => request(`/trips/${id}`, { method: 'PUT', body: data }),

  getDrivers:    ()         => request('/users?role=driver'),

  getParkingLots:    ()     => request('/parking-lots'),
  getServiceStations:()     => request('/service-stations'),

  getStats: (from, to) => {
    const qs = new URLSearchParams();
    if (from) qs.set('from', from);
    if (to)   qs.set('to', to);
    const suffix = qs.toString() ? `?${qs.toString()}` : '';
    return request(`/stats${suffix}`);
  },
};