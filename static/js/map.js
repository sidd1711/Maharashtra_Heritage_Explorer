document.addEventListener('DOMContentLoaded', () => {
  const mapEl = document.getElementById('maharashtraMap');
  if (!mapEl) return;

  const map = L.map('maharashtraMap').setView([19.1, 75.7], 7);
  const osmLayer = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
  }).addTo(map);

  // Automatic fallback if OpenStreetMap tile server blocks or rate-limits local requests
  let fallbackApplied = false;
  osmLayer.on('tileerror', () => {
    if (!fallbackApplied) {
      fallbackApplied = true;
      L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; OpenStreetMap contributors &copy; CARTO'
      }).addTo(map);
    }
  });

  const markerLayer = L.layerGroup().addTo(map);
  const categorySelect = document.getElementById('mapCategoryFilter');
  const regionSelect = document.getElementById('mapRegionFilter');
  const listContainer = document.getElementById('mapListContainer');
  const countEl = document.getElementById('mapResultCount');
  const locateBtn = document.getElementById('locateMeBtn');

  let userMarker = null;

  function loadDestinations() {
    if (listContainer) {
      listContainer.innerHTML = Array(3)
        .fill('<div class="col-md-6 col-lg-4"><div class="skeleton-shimmer skeleton-card"></div></div>')
        .join('');
    }
    const params = new URLSearchParams();
    if (categorySelect && categorySelect.value) params.set('category', categorySelect.value);
    if (regionSelect && regionSelect.value) params.set('region', regionSelect.value);

    fetch(`/map/api/destinations/?${params.toString()}`)
      .then(res => res.json())
      .then(data => {
        const items = data.destinations || [];
        markerLayer.clearLayers();
        if (countEl) countEl.textContent = `${items.length} destination${items.length === 1 ? '' : 's'} shown`;

        if (listContainer) {
          listContainer.innerHTML = items.length ? '' : '<div class="alert alert-light border">No destinations match the selected filters.</div>';
        }

        const bounds = [];
        items.forEach(d => {
          const gmapUrl = `https://www.google.com/maps/search/?api=1&query=${d.latitude},${d.longitude}`;
          const marker = L.marker([d.latitude, d.longitude]).addTo(markerLayer);
          marker.bindPopup(`
            <div style="min-width:200px;">
              <strong>${d.name}</strong><br>
              <span class="badge bg-secondary mb-1">${d.category}</span><br>
              <small>${d.district}, ${d.region}</small><br>
              <div class="d-flex gap-1 mt-2">
                <a href="${d.url}" class="btn btn-sm btn-warning text-white">Details</a>
                <a href="${gmapUrl}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-outline-primary">Google Maps</a>
              </div>
            </div>
          `);
          bounds.push([d.latitude, d.longitude]);

          if (listContainer) {
            const card = document.createElement('div');
            card.className = 'col-md-6 col-lg-4';
            card.innerHTML = `
              <div class="heritage-card p-3">
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="category-badge"><i class="${d.icon_class}"></i> ${d.category}</span>
                  <small class="text-muted-editorial">${d.district}</small>
                </div>
                <h5 class="font-editorial mb-2">${d.name}</h5>
                <p class="small text-muted-editorial flex-grow-1">${d.short_description}</p>
                <div class="d-flex gap-2 mt-2">
                  <a href="${d.url}" class="btn btn-sm btn-outline-indigo flex-grow-1">Explore Site</a>
                  <a href="${gmapUrl}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-saffron"><i class="fa-solid fa-location-dot me-1"></i>Maps</a>
                </div>
              </div>
            `;
            listContainer.appendChild(card);
          }
        });

        if (bounds.length > 0) {
          map.fitBounds(bounds, { padding: [35, 35], maxZoom: 10 });
        }
      });
  }

  if (categorySelect) categorySelect.addEventListener('change', loadDestinations);
  if (regionSelect) regionSelect.addEventListener('change', loadDestinations);

  if (locateBtn && navigator.geolocation) {
    locateBtn.addEventListener('click', () => {
      navigator.geolocation.getCurrentPosition(
        pos => {
          const { latitude, longitude } = pos.coords;
          if (userMarker) map.removeLayer(userMarker);
          userMarker = L.circleMarker([latitude, longitude], {
            radius: 8,
            color: '#D97732',
            fillColor: '#D97732',
            fillOpacity: 0.85
          }).addTo(map).bindPopup('Your approximate location').openPopup();
          map.setView([latitude, longitude], 9);
        },
        () => {
          alert('Location access is blocked in your browser. Click the site-info icon next to the URL bar, set Location to "Allow", or open the map at http://localhost:8000/map/ and try again.');
        }
      );
    });
  }

  loadDestinations();
});
