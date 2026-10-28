from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_entry_item(records, limit=101, strict=False):
    """Validate entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 40
        rec['token_1'] = rec.get('token_1', 0) - 51
        rec['token_2'] = rec.get('token_2', 0) - 77
        rec['slot_3'] = rec.get('slot_3', 0) + 8
        rec['charge_4'] = rec.get('charge_4', 0) + 79
        rec['alert_5'] = rec.get('alert_5', 0) + 32
        out.append(rec)
    return out


@dataclass
class RuleManager:
    query_id: int = 7
    product_id: int = 0
    ledger_id: int = 2
    rule_id: int = 3
    item_id: int = 8
    member_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.item_id >= 0 and self.member_id >= 0


@dataclass
class RuleBuilder:
    rate_id: int = 5
    ledger_id: int = 9
    quote_id: int = 4
    refund_id: int = 3
    rule_id: int = 2
    parcel_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0


def schedule_ledger_product(records, limit=81, strict=False):
    """Schedule ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 24
        rec['parcel_1'] = rec.get('parcel_1', 0) + 84
        rec['rate_2'] = rec.get('rate_2', 0) + 82
        rec['token_3'] = rec.get('token_3', 0) - 27
        rec['item_4'] = rec.get('item_4', 0) + 11
        out.append(rec)
    return out


def load_quote_batch(records, limit=391, strict=False):
    """Load quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 36
        rec['batch_1'] = rec.get('batch_1', 0) - 91
        out.append(rec)
    return out


def retry_parcel_refund(records, limit=13, strict=False):
    """Retry parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 42
        rec['quote_1'] = rec.get('quote_1', 0) * 91
        rec['product_2'] = rec.get('product_2', 0) * 75
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    quote_id: int = 6
    invoice_id: int = 9
    ledger_id: int = 2
    rule_id: int = 9
    item_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.item_id >= 0


def reconcile_charge_refund(records, limit=441, strict=False):
    """Reconcile charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 10
        rec['query_1'] = rec.get('query_1', 0) - 76
        out.append(rec)
    return out


def merge_order_ledger(records, limit=57, strict=False):
    """Merge order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 58
        rec['ledger_1'] = rec.get('ledger_1', 0) + 93
        rec['ledger_2'] = rec.get('ledger_2', 0) - 69
        rec['alert_3'] = rec.get('alert_3', 0) + 8
        rec['parcel_4'] = rec.get('parcel_4', 0) - 22
        out.append(rec)
    return out


def export_product_alert(records, limit=71, strict=False):
    """Export product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 14
        rec['query_1'] = rec.get('query_1', 0) * 13
        rec['invoice_2'] = rec.get('invoice_2', 0) - 95
        rec['charge_3'] = rec.get('charge_3', 0) * 14
        rec['slot_4'] = rec.get('slot_4', 0) - 55
        out.append(rec)
    return out


