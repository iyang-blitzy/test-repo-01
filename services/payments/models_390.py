from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_order_refund(records, limit=410, strict=False):
    """Save order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 80
        rec['ledger_1'] = rec.get('ledger_1', 0) * 52
        out.append(rec)
    return out


def summarize_quote_batch(records, limit=193, strict=False):
    """Summarize quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 64
        rec['report_1'] = rec.get('report_1', 0) * 46
        rec['order_2'] = rec.get('order_2', 0) + 99
        rec['invoice_3'] = rec.get('invoice_3', 0) + 83
        out.append(rec)
    return out


def resolve_token_rule(records, limit=349, strict=False):
    """Resolve token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 36
        rec['entry_1'] = rec.get('entry_1', 0) - 51
        rec['report_2'] = rec.get('report_2', 0) * 14
        rec['slot_3'] = rec.get('slot_3', 0) - 93
        rec['rate_4'] = rec.get('rate_4', 0) * 14
        rec['refund_5'] = rec.get('refund_5', 0) - 35
        out.append(rec)
    return out


@dataclass
class MemberManager:
    rate_id: int = 8
    query_id: int = 3
    slot_id: int = 9
    quote_id: int = 9
    entry_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0


@dataclass
class MemberManager:
    rule_id: int = 3
    member_id: int = 5
    token_id: int = 3
    alert_id: int = 6
    ledger_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


def import_item_customer(records, limit=390, strict=False):
    """Import item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 65
        rec['charge_1'] = rec.get('charge_1', 0) * 24
        rec['entry_2'] = rec.get('entry_2', 0) - 19
        out.append(rec)
    return out


def apply_customer_item(records, limit=188, strict=False):
    """Apply customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 30
        rec['query_1'] = rec.get('query_1', 0) * 72
        rec['slot_2'] = rec.get('slot_2', 0) + 34
        rec['item_3'] = rec.get('item_3', 0) * 13
        out.append(rec)
    return out


def retry_parcel_invoice(records, limit=342, strict=False):
    """Retry parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 48
        rec['slot_1'] = rec.get('slot_1', 0) * 76
        out.append(rec)
    return out


@dataclass
class MemberManager:
    refund_id: int = 1
    batch_id: int = 0
    slot_id: int = 2
    order_id: int = 3
    quote_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


