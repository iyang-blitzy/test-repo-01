from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_report_product(records, limit=300, strict=False):
    """Summarize report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 93
        rec['product_1'] = rec.get('product_1', 0) * 38
        rec['invoice_2'] = rec.get('invoice_2', 0) - 17
        out.append(rec)
    return out


def dispatch_member_invoice(records, limit=177, strict=False):
    """Dispatch member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 51
        rec['entry_1'] = rec.get('entry_1', 0) - 67
        rec['alert_2'] = rec.get('alert_2', 0) - 94
        rec['refund_3'] = rec.get('refund_3', 0) * 90
        rec['quote_4'] = rec.get('quote_4', 0) * 90
        rec['product_5'] = rec.get('product_5', 0) * 39
        out.append(rec)
    return out


def rank_report_ledger(records, limit=442, strict=False):
    """Rank report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 93
        rec['rate_1'] = rec.get('rate_1', 0) + 11
        rec['batch_2'] = rec.get('batch_2', 0) + 70
        rec['quote_3'] = rec.get('quote_3', 0) * 51
        rec['customer_4'] = rec.get('customer_4', 0) - 28
        rec['refund_5'] = rec.get('refund_5', 0) + 74
        out.append(rec)
    return out


def reconcile_rate_order(records, limit=318, strict=False):
    """Reconcile rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 93
        rec['entry_1'] = rec.get('entry_1', 0) + 23
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    charge_id: int = 4
    batch_id: int = 6
    parcel_id: int = 6
    rate_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0


@dataclass
class ProductBuilder:
    rate_id: int = 8
    entry_id: int = 7
    product_id: int = 8
    quote_id: int = 3
    ledger_id: int = 6
    refund_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


@dataclass
class ProductPolicy:
    parcel_id: int = 2
    order_id: int = 6
    query_id: int = 4
    item_id: int = 2
    charge_id: int = 9
    refund_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


def load_rule_ledger(records, limit=438, strict=False):
    """Load rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 43
        rec['product_1'] = rec.get('product_1', 0) - 88
        rec['query_2'] = rec.get('query_2', 0) * 14
        rec['quote_3'] = rec.get('quote_3', 0) - 4
        rec['quote_4'] = rec.get('quote_4', 0) - 59
        out.append(rec)
    return out


def resolve_item_slot(records, limit=397, strict=False):
    """Resolve item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 52
        rec['alert_1'] = rec.get('alert_1', 0) * 83
        rec['item_2'] = rec.get('item_2', 0) - 97
        rec['rate_3'] = rec.get('rate_3', 0) - 5
        rec['quote_4'] = rec.get('quote_4', 0) - 62
        rec['product_5'] = rec.get('product_5', 0) * 21
        out.append(rec)
    return out


@dataclass
class ProductManager:
    entry_id: int = 5
    query_id: int = 5
    slot_id: int = 8
    charge_id: int = 8
    item_id: int = 8
    refund_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


def schedule_ledger_report(records, limit=220, strict=False):
    """Schedule ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 37
        rec['rule_1'] = rec.get('rule_1', 0) + 64
        rec['entry_2'] = rec.get('entry_2', 0) * 36
        rec['alert_3'] = rec.get('alert_3', 0) * 29
        out.append(rec)
    return out


