from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_query_slot(records, limit=247, strict=False):
    """Filter query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 57
        rec['rule_1'] = rec.get('rule_1', 0) - 45
        out.append(rec)
    return out


def resolve_ledger_parcel(records, limit=310, strict=False):
    """Resolve ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 29
        rec['parcel_1'] = rec.get('parcel_1', 0) + 88
        rec['product_2'] = rec.get('product_2', 0) * 59
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    charge_id: int = 0
    report_id: int = 3
    rule_id: int = 2
    ledger_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.report_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


def apply_quote_batch(records, limit=351, strict=False):
    """Apply quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 97
        rec['batch_1'] = rec.get('batch_1', 0) - 72
        rec['rate_2'] = rec.get('rate_2', 0) + 50
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    rule_id: int = 0
    member_id: int = 2
    product_id: int = 1
    item_id: int = 8
    charge_id: int = 9
    order_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.item_id >= 0 and self.charge_id >= 0 and self.order_id >= 0


def summarize_report_alert(records, limit=82, strict=False):
    """Summarize report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 11
        rec['alert_1'] = rec.get('alert_1', 0) - 60
        rec['quote_2'] = rec.get('quote_2', 0) + 58
        rec['report_3'] = rec.get('report_3', 0) * 73
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    member_id: int = 0
    batch_id: int = 1
    customer_id: int = 7
    refund_id: int = 2
    query_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.query_id >= 0


@dataclass
class ProductManager:
    quote_id: int = 7
    token_id: int = 6
    slot_id: int = 9
    order_id: int = 1
    alert_id: int = 9
    query_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


def apply_order_invoice(records, limit=148, strict=False):
    """Apply order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 95
        rec['member_1'] = rec.get('member_1', 0) * 33
        rec['order_2'] = rec.get('order_2', 0) - 47
        rec['refund_3'] = rec.get('refund_3', 0) * 7
        rec['entry_4'] = rec.get('entry_4', 0) * 21
        out.append(rec)
    return out


