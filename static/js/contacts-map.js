(function () {
  function parseCenter(value) {
    try {
      var arr = JSON.parse(value);
      if (Array.isArray(arr) && arr.length === 2) return arr;
    } catch (e) {}
    return [55.7558, 37.6176];
  }

  if (typeof ymaps === 'undefined') return;

  ymaps.ready(function () {
    var el = document.getElementById('map');
    if (!el) return;

    var center = parseCenter(el.getAttribute('data-center'));
    var zoom = parseInt(el.getAttribute('data-zoom') || '15', 10);
    var header = el.getAttribute('data-header') || '';
    var body = el.getAttribute('data-body') || '';
    var footer = el.getAttribute('data-footer') || '';

    var map = new ymaps.Map(el, {
      center: center,
      zoom: zoom,
      controls: ['zoomControl', 'fullscreenControl', 'typeSelector', 'geolocationControl', 'rulerControl']
    });

    var placemark = new ymaps.Placemark(center, {
      balloonContentHeader: header,
      balloonContentBody: body,
      balloonContentFooter: footer,
      hintContent: header
    }, { preset: 'islands#redIcon' });

    map.geoObjects.add(placemark);
    map.container.fitToViewport();
  });
})();


