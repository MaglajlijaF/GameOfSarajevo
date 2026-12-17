import type { Action } from '../core/input';

/**
 * On-screen touch controls for phones and tablets. A DOM overlay above the
 * canvas: a d-pad on the left, action buttons on the right. Controls.update()
 * ORs `touchDown` into the keyboard state, so the game logic is unchanged.
 */
export const touchDown = new Set<Action>();

let enabled: boolean | null = null;
export function isTouch(): boolean {
  if (enabled === null) {
    const q = typeof location !== 'undefined' ? new URLSearchParams(location.search) : null;
    if (q?.get('touch') === '1') enabled = true;
    else if (q?.get('touch') === '0') enabled = false;
    else enabled = typeof window !== 'undefined' && (window.matchMedia?.('(pointer: coarse)').matches || 'ontouchstart' in window);
  }
  return enabled;
}

const LABELS: Partial<Record<Action, string>> = {
  left: '◀', right: '▶', up: '▲', down: '▼', jump: 'SKOK', attack: 'NAPAD', dash: 'DASH', super: 'SUPER', pause: 'II',
};
/** Prompt text uses words: the pixel font has no arrow glyphs. */
const WORDS: Partial<Record<Action, string>> = { left: 'LIJEVO', right: 'DESNO', up: 'GORE', down: 'DOLJE', pause: 'PAUZA' };
/** Button name shown in prompts instead of a keyboard key. */
export function touchLabel(a: Action): string { return WORDS[a] ?? LABELS[a] ?? a; }

let root: HTMLDivElement | null = null;

const CSS = `
#touch{position:fixed;inset:0;pointer-events:none;z-index:10;display:none;font-family:monospace;user-select:none;-webkit-user-select:none}
#touch.on{display:block}
#touch .b{position:absolute;pointer-events:auto;touch-action:none;border-radius:50%;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:13px;text-shadow:0 1px 2px #000}
#touch .b.down{background:rgba(255,210,90,.45);border-color:#ffd25a}
#touch .pad{position:absolute;left:calc(14px + env(safe-area-inset-left));bottom:14px;width:150px;height:150px;pointer-events:auto;touch-action:none;border-radius:50%;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.25)}
#touch .pad i{position:absolute;color:rgba(255,255,255,.7);font-style:normal;font-size:18px;width:30px;text-align:center}
#touch .knob{position:absolute;width:56px;height:56px;border-radius:50%;background:rgba(255,255,255,.3);left:47px;top:47px;pointer-events:none}
#rotate{position:fixed;inset:0;z-index:20;background:#0b0b14;color:#ffd25a;display:none;align-items:center;justify-content:center;text-align:center;font:bold 20px monospace;padding:24px}
@media (orientation:portrait){#rotate.need{display:flex}}
`;

function btn(parent: HTMLElement, a: Action, style: string, size: number): void {
  const el = document.createElement('div');
  el.className = 'b';
  el.textContent = LABELS[a] ?? a;
  el.style.cssText = `${style};width:${size}px;height:${size}px`;
  const set = (on: boolean) => { if (on) touchDown.add(a); else touchDown.delete(a); el.classList.toggle('down', on); };
  el.addEventListener('pointerdown', (e) => { e.preventDefault(); el.setPointerCapture(e.pointerId); set(true); });
  for (const ev of ['pointerup', 'pointercancel', 'lostpointercapture']) el.addEventListener(ev, () => set(false));
  parent.appendChild(el);
}

function pad(parent: HTMLElement): void {
  const el = document.createElement('div');
  el.className = 'pad';
  el.innerHTML = '<i style="left:60px;top:4px">▲</i><i style="left:60px;bottom:4px">▼</i><i style="left:4px;top:62px">◀</i><i style="right:4px;top:62px">▶</i><div class="knob"></div>';
  const knob = el.querySelector('.knob') as HTMLDivElement;
  let id: number | null = null;
  const clear = () => { for (const a of ['left', 'right', 'up', 'down'] as Action[]) touchDown.delete(a); knob.style.transform = ''; };
  const move = (e: PointerEvent) => {
    const r = el.getBoundingClientRect();
    const dx = e.clientX - (r.left + r.width / 2);
    const dy = e.clientY - (r.top + r.height / 2);
    clear();
    const dead = r.width * 0.14;
    // Horizontal wins unless the thumb is clearly vertical; diagonals give both.
    if (dx < -dead) touchDown.add('left');
    if (dx > dead) touchDown.add('right');
    if (dy < -dead * 1.6) touchDown.add('up');
    if (dy > dead * 1.6) touchDown.add('down');
    const len = Math.hypot(dx, dy), max = r.width * 0.32, k = len > max ? max / len : 1;
    knob.style.transform = `translate(${dx * k}px,${dy * k}px)`;
  };
  el.addEventListener('pointerdown', (e) => { e.preventDefault(); id = e.pointerId; el.setPointerCapture(e.pointerId); move(e); });
  el.addEventListener('pointermove', (e) => { if (e.pointerId === id) move(e); });
  for (const ev of ['pointerup', 'pointercancel', 'lostpointercapture']) el.addEventListener(ev, (e) => { if ((e as PointerEvent).pointerId === id) { id = null; clear(); } });
  parent.appendChild(el);
}

/** Builds the overlay once (touch devices only). Hidden until a stage runs. */
export function initTouch(onGesture: () => void): void {
  if (!isTouch() || root) return;
  const style = document.createElement('style');
  style.textContent = CSS;
  document.head.appendChild(style);
  root = document.createElement('div');
  root.id = 'touch';
  pad(root);
  const R = 'right:calc(14px + env(safe-area-inset-right))';
  btn(root, 'jump', `${R};bottom:18px`, 74);
  btn(root, 'attack', 'right:calc(100px + env(safe-area-inset-right));bottom:44px', 70);
  btn(root, 'dash', `${R};bottom:104px`, 56);
  btn(root, 'super', 'right:calc(92px + env(safe-area-inset-right));bottom:124px', 54);
  btn(root, 'pause', `${R};top:10px;border-radius:10px`, 40);
  document.body.appendChild(root);

  const rot = document.createElement('div');
  rot.id = 'rotate';
  rot.className = 'need';
  rot.innerHTML = '⟳<br><br>Okreni telefon vodoravno<br><small style="color:#aaa">Rotate your phone to landscape</small>';
  document.body.appendChild(rot);

  // iOS only unlocks Web Audio inside a real gesture handler.
  const unlock = () => onGesture();
  document.addEventListener('touchend', unlock, { passive: true });
  document.addEventListener('pointerup', unlock, { passive: true });
  // Stop long-press menus and double-tap zoom from fighting the controls.
  document.addEventListener('contextmenu', (e) => e.preventDefault());
  document.addEventListener('dblclick', (e) => e.preventDefault());
}

/** Shows the buttons during stages and hides them in menus. */
export function showTouch(on: boolean): void {
  if (!root) return;
  root.classList.toggle('on', on);
  if (!on) touchDown.clear();
}
