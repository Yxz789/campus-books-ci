// 与 src/price.py 同一套业务规则的前端实现（UI 测试的被测对象）
const RATES = { "全新": 0.9, "九成新": 0.8, "八成新": 0.7 };
const MIN_PRICE = 1.0;

function calcDiscount(price, condition, level) {
  const rate = RATES[condition];
  if (rate === undefined) throw new Error("未知成色");
  if (!(price > 0)) throw new Error("价格必须大于 0");
  if (level < 0 || level > 3) throw new Error("会员等级必须在 0~3 之间");
  const final = price * rate * (1 - level * 0.05);
  return Math.round(Math.max(final, MIN_PRICE) * 100) / 100;
}

document.getElementById("calc").addEventListener("click", () => {
  const out = document.getElementById("result");
  const price = parseFloat(document.getElementById("price").value);
  const condition = document.getElementById("condition").value;
  const level = parseInt(document.getElementById("level").value, 10);
  try {
    const value = calcDiscount(price, condition, level);
    out.className = "ok";
    out.textContent = "折后价：" + value.toFixed(2) + " 元";
  } catch (e) {
    out.className = "err";
    out.textContent = "错误：" + e.message;
  }
});
