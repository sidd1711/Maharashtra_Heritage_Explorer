document.addEventListener('DOMContentLoaded', () => {
  const destDataEl = document.getElementById('planner-destinations-data');
  const existingEl = document.getElementById('planner-existing-stops');
  if (!destDataEl) return;

  const allDestinations = JSON.parse(destDataEl.textContent || '[]');
  let selectedStops = JSON.parse((existingEl && existingEl.textContent) || '[]');

  const selectEl = document.getElementById('destinationSelect');
  const dayInputEl = document.getElementById('stopDaySelect');
  const notesEl = document.getElementById('stopNotesInput');
  const addBtn = document.getElementById('addStopBtn');
  const listEl = document.getElementById('stopsList');
  const hiddenInput = document.getElementById('stopsJsonInput');
  const durationInput = document.getElementById('id_duration_days');
  const totalStopsEl = document.getElementById('summaryTotalStops');
  const totalDistEl = document.getElementById('summaryApproxDist');
  const totalCostEl = document.getElementById('summaryApproxCost');

  function haversineKm(lat1, lon1, lat2, lon2) {
    const toRad = d => (d * Math.PI) / 180;
    const R = 6371;
    const dLat = toRad(lat2 - lat1);
    const dLon = toRad(lon2 - lon1);
    const a =
      Math.sin(dLat / 2) ** 2 +
      Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  }

  function syncDayOptions() {
    if (!durationInput || !dayInputEl) return;
    const maxDays = Math.max(1, parseInt(durationInput.value || '1', 10));
    const current = parseInt(dayInputEl.value || '1', 10);
    dayInputEl.innerHTML = '';
    for (let d = 1; d <= maxDays; d++) {
      const opt = document.createElement('option');
      opt.value = d;
      opt.textContent = `Day ${d}`;
      dayInputEl.appendChild(opt);
    }
    dayInputEl.value = current <= maxDays ? current : 1;
  }

  function renderStops() {
    selectedStops.sort((a, b) => a.day - b.day);
    if (hiddenInput) hiddenInput.value = JSON.stringify(selectedStops);

    if (!listEl) return;
    if (selectedStops.length === 0) {
      listEl.innerHTML = '<div class="alert alert-light border text-center mb-0">No destinations added yet. Select a destination on the left to begin.</div>';
    } else {
      listEl.innerHTML = '';
      selectedStops.forEach((stop, idx) => {
        const row = document.createElement('div');
        row.className = 'd-flex flex-column flex-sm-row justify-content-between align-items-sm-center gap-2 p-3 border rounded-3 mb-2 bg-white';
        row.innerHTML = `
          <div>
            <span class="badge bg-indigo me-2">Day ${stop.day}</span>
            <strong>${stop.name}</strong>
            <small class="text-muted-editorial ms-1">(${stop.district})</small>
            ${stop.notes ? `<div class="small text-muted-editorial mt-1">${stop.notes}</div>` : ''}
          </div>
          <div class="d-flex gap-1">
            <button type="button" class="btn btn-sm btn-outline-secondary move-up" data-idx="${idx}" title="Move up"><i class="fa-solid fa-arrow-up"></i></button>
            <button type="button" class="btn btn-sm btn-outline-secondary move-down" data-idx="${idx}" title="Move down"><i class="fa-solid fa-arrow-down"></i></button>
            <button type="button" class="btn btn-sm btn-outline-danger remove-stop" data-idx="${idx}" title="Remove"><i class="fa-solid fa-trash"></i></button>
          </div>
        `;
        listEl.appendChild(row);
      });
    }

    // Update summary metrics
    if (totalStopsEl) totalStopsEl.textContent = selectedStops.length;
    let totalKm = 0;
    for (let i = 0; i < selectedStops.length - 1; i++) {
      totalKm += haversineKm(
        selectedStops[i].latitude,
        selectedStops[i].longitude,
        selectedStops[i + 1].latitude,
        selectedStops[i + 1].longitude
      );
    }
    if (totalDistEl) totalDistEl.textContent = `${totalKm.toFixed(1)} km (approx. straight-line)`;

    const knownCosts = selectedStops
      .map(s => s.estimated_cost_inr)
      .filter(c => c !== null && c !== undefined);
    if (totalCostEl) {
      totalCostEl.textContent = knownCosts.length
        ? `INR ${knownCosts.reduce((a, b) => a + b, 0)}`
        : 'Information not available';
    }
  }

  if (addBtn && selectEl) {
    addBtn.addEventListener('click', () => {
      const id = parseInt(selectEl.value, 10);
      const dest = allDestinations.find(d => d.id === id);
      if (!dest) return;
      selectedStops.push({
        destination_id: dest.id,
        name: dest.name,
        district: dest.district,
        latitude: dest.latitude,
        longitude: dest.longitude,
        estimated_cost_inr: dest.estimated_cost_inr,
        day: parseInt(dayInputEl.value || '1', 10),
        notes: notesEl ? notesEl.value.trim() : ''
      });
      if (notesEl) notesEl.value = '';
      renderStops();
    });
  }

  if (listEl) {
    listEl.addEventListener('click', e => {
      const btn = e.target.closest('button');
      if (!btn) return;
      const idx = parseInt(btn.dataset.idx, 10);
      if (btn.classList.contains('remove-stop')) {
        selectedStops.splice(idx, 1);
      } else if (btn.classList.contains('move-up') && idx > 0) {
        [selectedStops[idx - 1], selectedStops[idx]] = [selectedStops[idx], selectedStops[idx - 1]];
      } else if (btn.classList.contains('move-down') && idx < selectedStops.length - 1) {
        [selectedStops[idx + 1], selectedStops[idx]] = [selectedStops[idx], selectedStops[idx + 1]];
      }
      renderStops();
    });
  }

  if (durationInput) durationInput.addEventListener('change', syncDayOptions);
  syncDayOptions();
  renderStops();
});
