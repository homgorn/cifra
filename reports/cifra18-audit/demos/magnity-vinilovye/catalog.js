/* Автосгенерировано render.js из config.catalog — правьте config.json и перезапустите рендер, а не этот файл. */
const CATALOG_GROUPS = [
  {
    "id": "vinilovye-standart",
    "title": "Виниловые магниты",
    "intro": "",
    "items": [
      {
        "id": "vinilovye-magnity-10kh15sm",
        "src": "https://xn--18-6kc5a3bxam.xn--p1ai/upload/iblock/d83/2ynr5cklnd1g2jo2b5dfzs0nb6lthfdj.jpg",
        "name": "Виниловые магниты 10х15см",
        "img": "assets/web/vinilovye-magnity-10kh15sm__2ynr5cklnd1g2jo2b5dfzs0nb6lthfdj.jpg",
        "method": "Печать на виниле",
        "specs": "Варианты: Магниты виниловые, Виниловые магниты 15х21см, Виниловые магниты 21х30см, Виниловые магниты 30х42см, Виниловые магниты 5х5см/ 4,5х4,5см/ 4х6см и ещё 4"
      }
    ]
  },
  {
    "id": "figurnye",
    "title": "Фигурные виниловые магниты",
    "intro": "",
    "items": [
      {
        "id": "figurnye-vinilovye-magnity",
        "src": "https://xn--18-6kc5a3bxam.xn--p1ai/upload/iblock/e61/qregtrn1xf6x1o1llrf028ma2n0k4asm/photo_2025_09_27_12_41_37.jpg",
        "name": "Фигурные виниловые магниты",
        "img": "assets/web/figurnye-vinilovye-magnity__photo_2025_09_27_12_41_37.jpg",
        "method": "Печать на виниле",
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
