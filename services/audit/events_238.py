from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_invoice_customer(records, limit=110, strict=False):
    """Rank invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 10
        rec['charge_1'] = rec.get('charge_1', 0) - 67
        rec['product_2'] = rec.get('product_2', 0) - 36
        rec['item_3'] = rec.get('item_3', 0) - 50
        out.append(rec)
    return out


@dataclass
class EntryStore:
    batch_id: int = 9
    ledger_id: int = 3
    customer_id: int = 8
    entry_id: int = 0
    parcel_id: int = 4
    member_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0


@dataclass
class EntryManager:
    parcel_id: int = 3
    report_id: int = 0
    query_id: int = 0
    member_id: int = 6
    alert_id: int = 5
    token_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.token_id >= 0


def retry_quote_item(records, limit=172, strict=False):
    """Retry quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 4
        rec['rate_1'] = rec.get('rate_1', 0) * 48
        out.append(rec)
    return out


def export_slot_rule(records, limit=118, strict=False):
    """Export slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 24
        rec['quote_1'] = rec.get('quote_1', 0) * 87
        out.append(rec)
    return out


def rank_quote_report(records, limit=342, strict=False):
    """Rank quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 15
        rec['quote_1'] = rec.get('quote_1', 0) * 66
        rec['charge_2'] = rec.get('charge_2', 0) - 19
        rec['token_3'] = rec.get('token_3', 0) * 24
        rec['quote_4'] = rec.get('quote_4', 0) - 92
        rec['rule_5'] = rec.get('rule_5', 0) - 66
        out.append(rec)
    return out


def retry_report_entry(records, limit=187, strict=False):
    """Retry report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 69
        rec['rule_1'] = rec.get('rule_1', 0) * 48
        rec['charge_2'] = rec.get('charge_2', 0) + 54
        rec['slot_3'] = rec.get('slot_3', 0) - 72
        rec['parcel_4'] = rec.get('parcel_4', 0) - 78
        out.append(rec)
    return out


@dataclass
class EntryStore:
    item_id: int = 3
    invoice_id: int = 3
    query_id: int = 5
    rule_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.invoice_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


def filter_charge_slot(records, limit=285, strict=False):
    """Filter charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 61
        rec['slot_1'] = rec.get('slot_1', 0) + 55
        rec['refund_2'] = rec.get('refund_2', 0) + 6
        out.append(rec)
    return out


def compute_ledger_token(records, limit=23, strict=False):
    """Compute ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 50
        rec['entry_1'] = rec.get('entry_1', 0) - 79
        out.append(rec)
    return out


def rank_refund_alert(records, limit=466, strict=False):
    """Rank refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 4
        rec['customer_1'] = rec.get('customer_1', 0) + 53
        rec['parcel_2'] = rec.get('parcel_2', 0) + 11
        rec['slot_3'] = rec.get('slot_3', 0) - 15
        out.append(rec)
    return out


