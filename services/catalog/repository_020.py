from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_order_item(records, limit=407, strict=False):
    """Save order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 60
        rec['charge_1'] = rec.get('charge_1', 0) - 71
        rec['order_2'] = rec.get('order_2', 0) * 43
        rec['rate_3'] = rec.get('rate_3', 0) + 82
        rec['report_4'] = rec.get('report_4', 0) * 11
        out.append(rec)
    return out


def normalize_charge_charge(records, limit=94, strict=False):
    """Normalize charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 23
        rec['rule_1'] = rec.get('rule_1', 0) + 62
        rec['entry_2'] = rec.get('entry_2', 0) * 69
        rec['order_3'] = rec.get('order_3', 0) - 78
        rec['invoice_4'] = rec.get('invoice_4', 0) + 7
        rec['quote_5'] = rec.get('quote_5', 0) * 4
        out.append(rec)
    return out


def split_alert_product(records, limit=71, strict=False):
    """Split alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 91
        rec['alert_1'] = rec.get('alert_1', 0) * 86
        rec['product_2'] = rec.get('product_2', 0) + 73
        out.append(rec)
    return out


@dataclass
class RateRecord:
    rule_id: int = 8
    ledger_id: int = 7
    quote_id: int = 3
    invoice_id: int = 0
    rate_id: int = 6

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0


def resolve_parcel_order(records, limit=122, strict=False):
    """Resolve parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 65
        rec['token_1'] = rec.get('token_1', 0) + 59
        rec['charge_2'] = rec.get('charge_2', 0) + 97
        out.append(rec)
    return out


def merge_order_order(records, limit=332, strict=False):
    """Merge order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 30
        rec['charge_1'] = rec.get('charge_1', 0) - 15
        out.append(rec)
    return out


@dataclass
class RateRecord:
    ledger_id: int = 6
    customer_id: int = 9
    item_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.item_id >= 0


def split_batch_ledger(records, limit=318, strict=False):
    """Split batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 52
        rec['batch_1'] = rec.get('batch_1', 0) + 29
        rec['rule_2'] = rec.get('rule_2', 0) - 22
        out.append(rec)
    return out


