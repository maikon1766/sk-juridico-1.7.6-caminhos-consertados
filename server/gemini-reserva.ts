// 🛟 Reserva do Gemini (15/11): se o Google tirar um modelo do ar (erro 404 / NOT_FOUND),
// tenta o próximo nome da lista GEMINI_RESERVA e GUARDA o que funcionou para as próximas vezes.
// Assim o jurídico não para de funcionar quando o Google muda os nomes.
import { GEMINI_RESERVA } from "../shared/modelos-ia";

const troca = new Map<string, string>(); // modelo pedido → modelo que funcionou
const sumiu = (e: any) => {
  const t = String((e && (e.message || e.status || e.code)) || e);
  return /404|NOT_FOUND|not found|is not supported|no longer available|deprecated/i.test(t);
};

export function comReserva<T extends { models: any }>(cliente: T): T {
  const m = cliente.models;
  for (const nome of ["generateContent", "generateContentStream"]) {
    const original = m[nome] && m[nome].bind(m);
    if (!original) continue;
    m[nome] = async (pedido: any) => {
      const pedidoModelo = String(pedido && pedido.model || "");
      const primeiro = troca.get(pedidoModelo) || pedidoModelo;
      const fila = [primeiro, ...GEMINI_RESERVA.filter((x) => x !== primeiro)];
      let ultimo: any;
      for (const modelo of fila) {
        try {
          const r = await original({ ...pedido, model: modelo });
          if (modelo !== pedidoModelo) { troca.set(pedidoModelo, modelo); console.log("[gemini] o modelo " + pedidoModelo + " não existe mais; usando " + modelo); }
          return r;
        } catch (e) {
          ultimo = e;
          if (!sumiu(e) || !/^gemini/.test(modelo)) throw e;
        }
      }
      throw ultimo;
    };
  }
  return cliente;
}
