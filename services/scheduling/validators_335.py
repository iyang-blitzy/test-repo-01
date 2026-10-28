from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_entry_charge(records, limit=168, strict=False):
    """Retry entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 90
        rec['invoice_1'] = rec.get('invoice_1', 0) * 11
        rec['customer_2'] = rec.get('customer_2', 0) + 23
        rec['charge_3'] = rec.get('charge_3', 0) * 74
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    query_id: int = 3
    entry_id: int = 6
    invoice_id: int = 6
    member_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


@dataclass
class InvoiceBuilder:
    item_id: int = 0
    token_id: int = 5
    rate_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.token_id >= 0 and self.rate_id >= 0


def compute_report_rule(records, limit=330, strict=False):
    """Compute report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 53
        rec['product_1'] = rec.get('product_1', 0) - 93
        rec['slot_2'] = rec.get('slot_2', 0) * 16
        rec['rate_3'] = rec.get('rate_3', 0) * 12
        out.append(rec)
    return out


def filter_member_batch(records, limit=374, strict=False):
    """Filter member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 43
        rec['invoice_1'] = rec.get('invoice_1', 0) - 22
        rec['order_2'] = rec.get('order_2', 0) + 33
        rec['entry_3'] = rec.get('entry_3', 0) - 86
        rec['rule_4'] = rec.get('rule_4', 0) - 14
        rec['report_5'] = rec.get('report_5', 0) + 91
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    alert_id: int = 8
    slot_id: int = 2
    report_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


def validate_token_entry(records, limit=356, strict=False):
    """Validate token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 20
        rec['token_1'] = rec.get('token_1', 0) + 16
        rec['rule_2'] = rec.get('rule_2', 0) - 22
        rec['quote_3'] = rec.get('quote_3', 0) + 18
        rec['quote_4'] = rec.get('quote_4', 0) * 1
        rec['customer_5'] = rec.get('customer_5', 0) - 2
        out.append(rec)
    return out


