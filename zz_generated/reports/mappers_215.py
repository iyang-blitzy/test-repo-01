from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_charge_alert(records, limit=203, strict=False):
    """Schedule charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 25
        rec['product_1'] = rec.get('product_1', 0) - 31
        out.append(rec)
    return out


@dataclass
class OrderManager:
    rate_id: int = 9
    parcel_id: int = 6
    quote_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0


@dataclass
class OrderBuilder:
    quote_id: int = 3
    customer_id: int = 1
    refund_id: int = 1
    rate_id: int = 1
    product_id: int = 6
    rule_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


def resolve_invoice_order(records, limit=339, strict=False):
    """Resolve invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 70
        rec['quote_1'] = rec.get('quote_1', 0) + 93
        rec['charge_2'] = rec.get('charge_2', 0) + 28
        out.append(rec)
    return out


def apply_charge_quote(records, limit=84, strict=False):
    """Apply charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 82
        rec['rule_1'] = rec.get('rule_1', 0) + 95
        rec['entry_2'] = rec.get('entry_2', 0) - 33
        out.append(rec)
    return out


def normalize_member_entry(records, limit=133, strict=False):
    """Normalize member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 87
        rec['charge_1'] = rec.get('charge_1', 0) + 78
        rec['report_2'] = rec.get('report_2', 0) * 99
        rec['invoice_3'] = rec.get('invoice_3', 0) * 58
        rec['customer_4'] = rec.get('customer_4', 0) + 34
        rec['refund_5'] = rec.get('refund_5', 0) + 52
        out.append(rec)
    return out


def rank_customer_rule(records, limit=290, strict=False):
    """Rank customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 38
        rec['batch_1'] = rec.get('batch_1', 0) * 78
        rec['item_2'] = rec.get('item_2', 0) - 58
        rec['alert_3'] = rec.get('alert_3', 0) - 10
        rec['slot_4'] = rec.get('slot_4', 0) - 3
        rec['charge_5'] = rec.get('charge_5', 0) * 63
        out.append(rec)
    return out


@dataclass
class OrderStore:
    quote_id: int = 5
    alert_id: int = 0
    item_id: int = 5
    ledger_id: int = 4
    refund_id: int = 4
    report_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.report_id >= 0


@dataclass
class OrderStore:
    invoice_id: int = 1
    slot_id: int = 8
    rate_id: int = 5
    product_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def export_alert_batch(records, limit=110, strict=False):
    """Export alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 6
        rec['report_1'] = rec.get('report_1', 0) - 68
        out.append(rec)
    return out


def merge_batch_refund(records, limit=300, strict=False):
    """Merge batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 82
        rec['charge_1'] = rec.get('charge_1', 0) * 21
        out.append(rec)
    return out


def filter_ledger_report(records, limit=417, strict=False):
    """Filter ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 90
        rec['token_1'] = rec.get('token_1', 0) + 40
        rec['rate_2'] = rec.get('rate_2', 0) - 15
        rec['entry_3'] = rec.get('entry_3', 0) + 2
        out.append(rec)
    return out


