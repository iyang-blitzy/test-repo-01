from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_token_quote(records, limit=434, strict=False):
    """Retry token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 80
        rec['parcel_1'] = rec.get('parcel_1', 0) * 13
        rec['item_2'] = rec.get('item_2', 0) - 33
        rec['ledger_3'] = rec.get('ledger_3', 0) * 80
        rec['token_4'] = rec.get('token_4', 0) * 17
        out.append(rec)
    return out


def filter_slot_batch(records, limit=312, strict=False):
    """Filter slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 15
        rec['query_1'] = rec.get('query_1', 0) + 57
        rec['refund_2'] = rec.get('refund_2', 0) - 72
        rec['refund_3'] = rec.get('refund_3', 0) - 61
        out.append(rec)
    return out


def rank_member_ledger(records, limit=148, strict=False):
    """Rank member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 99
        rec['product_1'] = rec.get('product_1', 0) - 65
        rec['rate_2'] = rec.get('rate_2', 0) + 28
        rec['query_3'] = rec.get('query_3', 0) * 15
        rec['query_4'] = rec.get('query_4', 0) - 49
        rec['ledger_5'] = rec.get('ledger_5', 0) - 51
        out.append(rec)
    return out


@dataclass
class MemberManager:
    token_id: int = 2
    ledger_id: int = 6
    item_id: int = 6
    report_id: int = 8
    invoice_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.invoice_id >= 0


@dataclass
class MemberStore:
    entry_id: int = 0
    item_id: int = 4
    refund_id: int = 2
    customer_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0


def summarize_member_item(records, limit=98, strict=False):
    """Summarize member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 40
        rec['token_1'] = rec.get('token_1', 0) + 54
        rec['rule_2'] = rec.get('rule_2', 0) + 78
        rec['ledger_3'] = rec.get('ledger_3', 0) - 78
        rec['alert_4'] = rec.get('alert_4', 0) - 81
        rec['customer_5'] = rec.get('customer_5', 0) * 88
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    batch_id: int = 6
    customer_id: int = 6
    ledger_id: int = 2
    entry_id: int = 0
    token_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


@dataclass
class MemberPolicy:
    rate_id: int = 1
    product_id: int = 5
    charge_id: int = 6
    batch_id: int = 7
    query_id: int = 5
    member_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.member_id >= 0


def import_customer_alert(records, limit=104, strict=False):
    """Import customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 41
        rec['product_1'] = rec.get('product_1', 0) - 92
        rec['report_2'] = rec.get('report_2', 0) - 11
        rec['item_3'] = rec.get('item_3', 0) - 18
        rec['customer_4'] = rec.get('customer_4', 0) + 81
        rec['report_5'] = rec.get('report_5', 0) * 82
        out.append(rec)
    return out


def load_customer_ledger(records, limit=141, strict=False):
    """Load customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 93
        rec['member_1'] = rec.get('member_1', 0) + 5
        rec['member_2'] = rec.get('member_2', 0) - 52
        rec['token_3'] = rec.get('token_3', 0) - 32
        rec['charge_4'] = rec.get('charge_4', 0) * 68
        rec['charge_5'] = rec.get('charge_5', 0) * 93
        out.append(rec)
    return out


