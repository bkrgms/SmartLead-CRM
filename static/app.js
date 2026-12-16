const $ = id => document.getElementById(id);
const categories = {pricing: 'Fiyat bilgisi', appointment: 'Randevu', documents: 'Evrak', application: 'Başvuru', other: 'Diğer'};
const statuses = {new: 'Yeni', in_progress: 'İşlemde', resolved: 'Tamamlandı'};
let messages = [];
let lastEvent = null;

async function api(url, method = 'GET', body) {
  const options = {method};
  if (body !== undefined) {
    options.headers = {'Content-Type': 'application/json'};
    options.body = JSON.stringify(body);
  }
  const response = await fetch(url, options);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

function feedback(text) { $('feedback').textContent = text; }

function render() {
  $('total').textContent = messages.length;
  for (const status of Object.keys(statuses)) {
    $(status).textContent = messages.filter(m => m.status === status).length;
  }
  const visible = messages.filter(m => $('filter').value === 'all' || m.status === $('filter').value);
  const root = $('messages');
  root.replaceChildren();
  if (!visible.length) {
    const p = document.createElement('p'); p.className = 'empty';
    p.textContent = 'Henüz gösterilecek mesaj yok.'; root.append(p);
  }
  for (const m of visible) {
    const article = document.createElement('article'); article.className = 'message';
    const meta = document.createElement('div'); meta.className = 'meta';
    const channel = document.createElement('span'); channel.className = 'channel ' + m.channel;
    channel.textContent = m.channel === 'instagram' ? 'Instagram' : 'WhatsApp';
    const sender = document.createElement('strong'); sender.textContent = m.sender_id;
    const date = document.createElement('small');
    date.textContent = new Date(m.created_at.replace(' ', 'T') + 'Z').toLocaleString('tr-TR');
    meta.append(channel, sender, date);
    const text = document.createElement('p'); text.textContent = m.text;
    const bottom = document.createElement('div'); bottom.className = 'meta';
    const category = document.createElement('span'); category.className = 'category';
    category.textContent = categories[m.category] || m.category;
    const select = document.createElement('select'); select.setAttribute('aria-label', 'Mesaj durumu');
    for (const [value, label] of Object.entries(statuses)) {
      const option = new Option(label, value); select.add(option);
    }
    select.value = m.status;
    select.addEventListener('change', async () => {
      select.disabled = true;
      try {
        await api(`/api/messages/${m.id}/status`, 'PATCH', {status: select.value});
        await load();
      } catch (error) { feedback('Durum güncellenemedi: ' + error.message); select.value = m.status; }
      finally { select.disabled = false; }
    });
    bottom.append(category, select); article.append(meta, text, bottom); root.append(article);
  }
}

async function load() { messages = await api('/api/messages'); render(); }
async function sendEvent(event) {
  $('send').disabled = true; $('retry').disabled = true;
  try {
    const result = await api('/webhooks/demo', 'POST', event);
    lastEvent = event;
    feedback(result.duplicate ? 'Tekrar gelen olay: ikinci kayıt oluşturulmadı.' : 'Mesaj kaydedildi.');
    await load();
  } catch (error) { feedback('İşlem başarısız: ' + error.message); }
  finally { $('send').disabled = false; $('retry').disabled = !lastEvent; }
}
$('event-form').addEventListener('submit', event => {
  event.preventDefault();
  sendEvent({channel: $('channel').value, sender_id: $('sender').value.trim(),
    message_id: crypto.randomUUID(), text: $('message').value.trim()});
});
$('retry').addEventListener('click', () => { if (lastEvent) sendEvent(lastEvent); });
$('refresh').addEventListener('click', () => load().catch(e => feedback(e.message)));
$('filter').addEventListener('change', render);
load().catch(e => feedback('Veriler alınamadı: ' + e.message));
