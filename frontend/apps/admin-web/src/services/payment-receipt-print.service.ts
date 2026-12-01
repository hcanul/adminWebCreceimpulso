import QRCode from 'qrcode';
import { receiptsService } from './receipts.service';
import { receiptPrintDocument, type ReceiptPrintFormat } from './receipt-print.service';
import { renderDocumentPrintWindow } from './document-print.service';

/** A saved payment is fetched by its exact UUID; printing never posts another payment. */
export async function printSavedPayment(target: Window, id: string, format: ReceiptPrintFormat) {
  const receipt = await receiptsService.get(id);
  const qr = await QRCode.toDataURL(receipt.verification_url, {
    width: 440,
    margin: 4,
    errorCorrectionLevel: 'M',
  });
  const logo = new URL(`${import.meta.env.BASE_URL}crece-impulso-logo.png`, window.location.href)
    .href;
  await renderDocumentPrintWindow(
    target,
    receiptPrintDocument(receipt, qr, logo, format),
    (doc) => {
      if (format === 'letter') {
        if (
          [...doc.querySelectorAll<HTMLElement>('.copy')].some(
            (copy) => copy.scrollHeight > copy.clientHeight + 2,
          )
        ) {
          throw new Error(
            'El detalle no cabe en media carta. Selecciona formato ticket y reimprime el comprobante guardado.',
          );
        }
      } else {
        const height = Math.min(
          2000,
          Math.max(60, Math.ceil((doc.body.getBoundingClientRect().height * 25.4) / 96) + 6),
        );
        const style = doc.createElement('style');
        style.textContent = `@page { size: ${format === 'ticket58' ? 58 : 80}mm ${height}mm; margin:3mm; }`;
        doc.head.appendChild(style);
      }
    },
  );
}
