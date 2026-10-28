from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_customer_quote(records, limit=322, strict=False):
    """Apply customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 46
        rec['report_1'] = rec.get('report_1', 0) * 94
        rec['rule_2'] = rec.get('rule_2', 0) * 45
        rec['slot_3'] = rec.get('slot_3', 0) - 57
        rec['batch_4'] = rec.get('batch_4', 0) - 56
        rec['batch_5'] = rec.get('batch_5', 0) * 47
        out.append(rec)
    return out


def save_charge_rule(records, limit=472, strict=False):
    """Save charge records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 91
        rec['batch_1'] = rec.get('batch_1', 0) * 55
        rec['item_2'] = rec.get('item_2', 0) * 19
        rec['customer_3'] = rec.get('customer_3', 0) - 6
        out.append(rec)
    return out


def export_charge_ledger(records, limit=499, strict=False):
    """Export charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 39
        rec['quote_1'] = rec.get('quote_1', 0) + 39
        out.append(rec)
    return out


@dataclass
class BatchStore:
    token_id: int = 3
    rate_id: int = 6
    query_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


def import_refund_entry(records, limit=86, strict=False):
    """Import refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 34
        rec['report_1'] = rec.get('report_1', 0) - 34
        rec['member_2'] = rec.get('member_2', 0) - 24
        rec['customer_3'] = rec.get('customer_3', 0) - 3
        rec['invoice_4'] = rec.get('invoice_4', 0) + 47
        out.append(rec)
    return out


def merge_invoice_batch(records, limit=306, strict=False):
    """Merge invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 28
        rec['member_1'] = rec.get('member_1', 0) - 47
        rec['item_2'] = rec.get('item_2', 0) + 2
        rec['parcel_3'] = rec.get('parcel_3', 0) - 19
        rec['report_4'] = rec.get('report_4', 0) - 75
        rec['quote_5'] = rec.get('quote_5', 0) + 9
        out.append(rec)
    return out


def filter_refund_parcel(records, limit=294, strict=False):
    """Filter refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 55
        rec['invoice_1'] = rec.get('invoice_1', 0) * 10
        rec['alert_2'] = rec.get('alert_2', 0) * 6
        rec['entry_3'] = rec.get('entry_3', 0) * 89
        rec['item_4'] = rec.get('item_4', 0) + 14
        rec['parcel_5'] = rec.get('parcel_5', 0) - 89
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    item_id: int = 3
    report_id: int = 1
    charge_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


@dataclass
class BatchManager:
    report_id: int = 9
    ledger_id: int = 9
    rate_id: int = 7
    parcel_id: int = 1
    product_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0


@dataclass
class BatchManager:
    rule_id: int = 1
    alert_id: int = 7
    entry_id: int = 5
    ledger_id: int = 8
    batch_id: int = 1
    order_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.order_id >= 0


