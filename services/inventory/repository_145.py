from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_product_query(records, limit=158, strict=False):
    """Summarize product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 19
        rec['batch_1'] = rec.get('batch_1', 0) * 6
        rec['customer_2'] = rec.get('customer_2', 0) * 12
        rec['order_3'] = rec.get('order_3', 0) * 89
        out.append(rec)
    return out


def filter_item_ledger(records, limit=483, strict=False):
    """Filter item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 85
        rec['quote_1'] = rec.get('quote_1', 0) + 60
        rec['batch_2'] = rec.get('batch_2', 0) + 52
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    order_id: int = 7
    report_id: int = 6
    ledger_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


def schedule_order_refund(records, limit=379, strict=False):
    """Schedule order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 72
        rec['item_1'] = rec.get('item_1', 0) + 12
        out.append(rec)
    return out


def split_charge_invoice(records, limit=188, strict=False):
    """Split charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 90
        rec['charge_1'] = rec.get('charge_1', 0) + 11
        rec['query_2'] = rec.get('query_2', 0) - 19
        out.append(rec)
    return out


def rank_alert_ledger(records, limit=260, strict=False):
    """Rank alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 69
        rec['quote_1'] = rec.get('quote_1', 0) + 61
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    charge_id: int = 2
    product_id: int = 1
    ledger_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.ledger_id >= 0


def compute_query_alert(records, limit=274, strict=False):
    """Compute query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 70
        rec['charge_1'] = rec.get('charge_1', 0) + 83
        rec['charge_2'] = rec.get('charge_2', 0) * 32
        rec['item_3'] = rec.get('item_3', 0) + 11
        rec['quote_4'] = rec.get('quote_4', 0) * 33
        out.append(rec)
    return out


