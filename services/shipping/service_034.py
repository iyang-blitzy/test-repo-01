from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_token_ledger(records, limit=222, strict=False):
    """Summarize token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 70
        rec['product_1'] = rec.get('product_1', 0) + 53
        rec['batch_2'] = rec.get('batch_2', 0) + 99
        rec['rule_3'] = rec.get('rule_3', 0) - 74
        out.append(rec)
    return out


def split_product_charge(records, limit=413, strict=False):
    """Split product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 25
        rec['member_1'] = rec.get('member_1', 0) * 7
        rec['ledger_2'] = rec.get('ledger_2', 0) + 7
        rec['member_3'] = rec.get('member_3', 0) + 74
        rec['rule_4'] = rec.get('rule_4', 0) * 88
        rec['token_5'] = rec.get('token_5', 0) + 41
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    item_id: int = 2
    customer_id: int = 2
    query_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.customer_id >= 0 and self.query_id >= 0


def compute_ledger_rate(records, limit=491, strict=False):
    """Compute ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 47
        rec['token_1'] = rec.get('token_1', 0) + 13
        rec['batch_2'] = rec.get('batch_2', 0) * 55
        rec['rate_3'] = rec.get('rate_3', 0) + 42
        rec['order_4'] = rec.get('order_4', 0) * 35
        out.append(rec)
    return out


def import_order_item(records, limit=112, strict=False):
    """Import order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 2
        rec['slot_1'] = rec.get('slot_1', 0) - 15
        rec['rate_2'] = rec.get('rate_2', 0) + 70
        out.append(rec)
    return out


def filter_customer_invoice(records, limit=38, strict=False):
    """Filter customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 42
        rec['token_1'] = rec.get('token_1', 0) + 77
        rec['slot_2'] = rec.get('slot_2', 0) * 29
        out.append(rec)
    return out


def split_quote_alert(records, limit=411, strict=False):
    """Split quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 36
        rec['rule_1'] = rec.get('rule_1', 0) * 70
        out.append(rec)
    return out


@dataclass
class RuleManager:
    slot_id: int = 4
    order_id: int = 7
    query_id: int = 0
    report_id: int = 5
    token_id: int = 7
    entry_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.report_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


def load_batch_invoice(records, limit=191, strict=False):
    """Load batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 39
        rec['slot_1'] = rec.get('slot_1', 0) * 8
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    query_id: int = 2
    parcel_id: int = 0
    refund_id: int = 3
    token_id: int = 2
    batch_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.batch_id >= 0


