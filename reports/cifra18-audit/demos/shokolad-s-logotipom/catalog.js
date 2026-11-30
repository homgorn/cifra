/* Автосгенерировано render.js из config.catalog — правьте config.json и перезапустите рендер, а не этот файл. */
const CATALOG_GROUPS = [
  {
    "id": "shokolad-pl",
    "title": "Шоколад 5 г",
    "intro": "",
    "items": [
      {
        "id": "shokolad-s-logotipom",
        "src": "https://xn--18-6kc5a3bxam.xn--p1ai/upload/iblock/a5b/kx7e49201b2ej2pjvtiabch38qo4bg2z.jpg",
        "name": "Шоколад с логотипом 5гр",
        "img": "assets/web/shokolad-s-logotipom__kx7e49201b2ej2pjvtiabch38qo4bg2z.jpg",
        "method": "Печать на упаковке",
        "specs": "Тираж и размер по расчёту",
        "priceSource": "https://xn--18-6kc5a3bxam.xn--p1ai/catalog/suvenirnaya-produktsiya/shokolad/shokolad-s-logotipom/"
      },
      {
        "id": "shokolad",
        "src": "https://xn--18-6kc5a3bxam.xn--p1ai/upload/iblock/694/hol3cieq55tjqc63th0hej1l1urr9ubq/89.gif",
        "name": "Шоколад",
        "img": "assets/web/shokolad__89.jpg",
        "method": "Печать на упаковке",
        "specs": "Тираж и размер по расчёту"
      }
    ]
  },
  {
    "id": "otkrytki",
    "title": "Открытки с шоколадом",
    "intro": "",
    "items": [
      {
        "id": "korobka-otkrytka-s-shokoladom-5gr",
        "src": "https://xn--18-6kc5a3bxam.xn--p1ai/upload/iblock/1e8/nrl3jz4np4oplsk3vu2uzqumqa5q22sh/34.gif",
        "name": "Коробка-открытка с шоколадом 5гр",
        "img": "assets/web/korobka-otkrytka-s-shokoladom-5gr__34.jpg",
        "method": "Печать на упаковке",
        "specs": "Тираж и размер по расчёту"
      }
    ]
  },
  {
    "id": "nabory",
    "title": "Наборы с шоколадом",
    "intro": "",
    "items": [
      {
        "id": "korobka-otkrytka-s-shokoladom-5gr-1",
        "src": "https://xn--18-6kc5a3bxam.xn--p1ai/upload/iblock/7a4/ajliltixfzk3qj7i4a87ps8dbbdsyqsd/45.gif",
        "name": "Шоколад 5гр. в коробке (18шт. в коробке)",
        "img": "assets/web/korobka-otkrytka-s-shokoladom-5gr-1__45.jpg",
        "method": "Печать на упаковке",
        "specs": "Тираж и размер по расчёту"
      }
    ]
  }
];
const QUIZ_COMMON_FIELDS = {
  "layoutOptions": [
    {
      "value": "ready",
      "label": "Есть готовый макет"
    },
    {
      "value": "need_design",
      "label": "Макета нет, нужна разработка"
    },
    {
      "value": "discuss",
      "label": "Обсудить требования"
    }
  ],
  "deadlineOptions": [
    {
      "value": "standard",
      "label": "Стандартный срок"
    },
    {
      "value": "urgent",
      "label": "Нужно срочно"
    }
  ],
  "deliveryOptions": [
    {
      "value": "izh",
      "label": "Ижевск, заберу сам"
    },
    {
      "value": "russia",
      "label": "Другой город, доставка СДЭК"
    }
  ]
};

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { CATALOG_GROUPS, QUIZ_COMMON_FIELDS };
} else {
  window.Catalog = { CATALOG_GROUPS, QUIZ_COMMON_FIELDS };
}
