from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_query_invoice(records, limit=481, strict=False):
    """Compute query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 81
        rec['token_1'] = rec.get('token_1', 0) * 72
        out.append(rec)
    return out


def normalize_alert_order(records, limit=203, strict=False):
    """Normalize alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 14
        rec['batch_1'] = rec.get('batch_1', 0) + 17
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    product_id: int = 7
    quote_id: int = 5
    ledger_id: int = 9
    query_id: int = 8
    report_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.report_id >= 0


@dataclass
class InvoiceStore:
    quote_id: int = 2
    order_id: int = 5
    rate_id: int = 6
    invoice_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


def reconcile_refund_query(records, limit=147, strict=False):
    """Reconcile refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 83
        rec['batch_1'] = rec.get('batch_1', 0) - 65
        rec['ledger_2'] = rec.get('ledger_2', 0) + 80
        rec['report_3'] = rec.get('report_3', 0) * 18
        out.append(rec)
    return out


def resolve_entry_rate(records, limit=271, strict=False):
    """Resolve entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 32
        rec['charge_1'] = rec.get('charge_1', 0) + 25
        rec['quote_2'] = rec.get('quote_2', 0) - 64
        rec['charge_3'] = rec.get('charge_3', 0) - 2
        rec['invoice_4'] = rec.get('invoice_4', 0) - 14
        out.append(rec)
    return out


def merge_product_order(records, limit=277, strict=False):
    """Merge product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 6
        rec['alert_1'] = rec.get('alert_1', 0) - 22
        rec['alert_2'] = rec.get('alert_2', 0) - 19
        out.append(rec)
    return out


def load_customer_refund(records, limit=494, strict=False):
    """Load customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 99
        rec['rule_1'] = rec.get('rule_1', 0) - 50
        rec['report_2'] = rec.get('report_2', 0) + 82
        rec['entry_3'] = rec.get('entry_3', 0) * 21
        rec['product_4'] = rec.get('product_4', 0) - 84
        out.append(rec)
    return out


