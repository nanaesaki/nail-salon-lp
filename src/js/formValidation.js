const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const TEL_PATTERN = /^[0-9-]{10,13}$/;

const validators = {
  name: (value) => {
    if (!value.trim()) return 'お名前を入力してください';
    return '';
  },
  email: (value) => {
    if (!value.trim()) return 'メールアドレスを入力してください';
    if (!EMAIL_PATTERN.test(value.trim())) return 'メールアドレスの形式が正しくありません';
    return '';
  },
  tel: (value) => {
    if (!value.trim()) return '電話番号を入力してください';
    if (!TEL_PATTERN.test(value.trim())) return '電話番号はハイフンなしの半角数字で入力してください';
    return '';
  },
  message: (value) => {
    if (!value.trim()) return 'お問い合わせ内容を入力してください';
    return '';
  },
};

function showError(field, message) {
  const errorEl = document.getElementById(`${field.name}-error`);
  if (errorEl) errorEl.textContent = message;
  field.setAttribute('aria-invalid', message ? 'true' : 'false');
}

function validateField(field) {
  const validate = validators[field.name];
  if (!validate) return true;

  const message = validate(field.value);
  showError(field, message);
  return !message;
}

export function initFormValidation() {
  const form = document.getElementById('contactForm');
  if (!form) return;

  const successEl = document.getElementById('formSuccess');
  const fields = Array.from(form.querySelectorAll('.form__input, .form__textarea'));
  const touched = new Set();

  fields.forEach((field) => {
    field.addEventListener('blur', () => {
      touched.add(field.name);
      validateField(field);
    });

    field.addEventListener('input', () => {
      if (touched.has(field.name)) {
        validateField(field);
      }
    });
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();

    let isValid = true;
    let firstInvalid = null;

    fields.forEach((field) => {
      touched.add(field.name);
      const fieldIsValid = validateField(field);
      if (!fieldIsValid) {
        isValid = false;
        if (!firstInvalid) firstInvalid = field;
      }
    });

    if (!isValid) {
      firstInvalid?.focus();
      if (successEl) successEl.hidden = true;
      return;
    }

    // 実際の送信は行わず、成功フィードバックのみ表示する
    form.reset();
    fields.forEach((field) => field.removeAttribute('aria-invalid'));
    touched.clear();

    if (successEl) {
      successEl.hidden = false;
      successEl.focus?.();
    }
  });
}
