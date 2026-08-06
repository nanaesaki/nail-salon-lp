import Swiper from 'swiper';
import { Pagination, Navigation, Keyboard, A11y } from 'swiper/modules';

export function initSliders() {
  if (document.getElementById('gallerySwiper')) {
    // eslint-disable-next-line no-new
    new Swiper('#gallerySwiper', {
      modules: [Pagination, Navigation, Keyboard, A11y],
      slidesPerView: 2,
      spaceBetween: 16,
      loop: true,
      keyboard: { enabled: true },
      pagination: {
        el: '#gallerySwiper .swiper-pagination',
        clickable: true,
      },
      navigation: {
        nextEl: '.gallery__nav-btn--next',
        prevEl: '.gallery__nav-btn--prev',
      },
      breakpoints: {
        768: { slidesPerView: 3, spaceBetween: 20 },
        1024: { slidesPerView: 4, spaceBetween: 24 },
      },
      a11y: {
        prevSlideMessage: '前の施工実績へ',
        nextSlideMessage: '次の施工実績へ',
      },
    });
  }

  if (document.getElementById('voiceSwiper')) {
    // eslint-disable-next-line no-new
    new Swiper('#voiceSwiper', {
      modules: [Pagination, Keyboard, A11y],
      slidesPerView: 1,
      spaceBetween: 20,
      loop: true,
      keyboard: { enabled: true },
      pagination: {
        el: '#voiceSwiper .swiper-pagination',
        clickable: true,
      },
      breakpoints: {
        768: { slidesPerView: 2, spaceBetween: 24 },
        1024: { slidesPerView: 3, spaceBetween: 28 },
      },
      a11y: {
        prevSlideMessage: '前のお客様の声へ',
        nextSlideMessage: '次のお客様の声へ',
      },
    });
  }
}
