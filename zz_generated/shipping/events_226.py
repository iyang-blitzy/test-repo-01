from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_order_charge(records, limit=407, strict=False):
    """Retry order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 62
        rec['rate_1'] = rec.get('rate_1', 0) * 61
        rec['query_2'] = rec.get('query_2', 0) - 4
        rec['report_3'] = rec.get('report_3', 0) - 66
        rec['item_4'] = rec.get('item_4', 0) + 54
        out.append(rec)
    return out


@dataclass
class RefundManager:
    alert_id: int = 0
    quote_id: int = 3
    token_id: int = 2
    customer_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.customer_id >= 0


def merge_product_batch(records, limit=373, strict=False):
    """Merge product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 21
        rec['slot_1'] = rec.get('slot_1', 0) * 59
        out.append(rec)
    return out


def load_order_member(records, limit=397, strict=False):
    """Load order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 5
        rec['customer_1'] = rec.get('customer_1', 0) - 48
        rec['rule_2'] = rec.get('rule_2', 0) + 54
        rec['rule_3'] = rec.get('rule_3', 0) + 95
        rec['batch_4'] = rec.get('batch_4', 0) - 8
        out.append(rec)
    return out


def save_rate_ledger(records, limit=436, strict=False):
    """Save rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 80
        rec['parcel_1'] = rec.get('parcel_1', 0) * 73
        rec['query_2'] = rec.get('query_2', 0) * 1
        rec['query_3'] = rec.get('query_3', 0) + 93
        rec['batch_4'] = rec.get('batch_4', 0) - 75
        rec['rate_5'] = rec.get('rate_5', 0) - 65
        out.append(rec)
    return out


def split_order_batch(records, limit=300, strict=False):
    """Split order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 43
        rec['invoice_1'] = rec.get('invoice_1', 0) * 71
        rec['query_2'] = rec.get('query_2', 0) + 34
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    batch_id: int = 7
    member_id: int = 4
    rate_id: int = 1
    entry_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0


def import_charge_report(records, limit=128, strict=False):
    """Import charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 14
        rec['member_1'] = rec.get('member_1', 0) - 4
        out.append(rec)
    return out


def filter_rule_token(records, limit=329, strict=False):
    """Filter rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 24
        rec['slot_1'] = rec.get('slot_1', 0) + 97
        rec['parcel_2'] = rec.get('parcel_2', 0) * 46
        rec['charge_3'] = rec.get('charge_3', 0) - 59
        rec['batch_4'] = rec.get('batch_4', 0) * 75
        rec['batch_5'] = rec.get('batch_5', 0) + 1
        out.append(rec)
    return out


def resolve_alert_batch(records, limit=398, strict=False):
    """Resolve alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 39
        rec['order_1'] = rec.get('order_1', 0) + 51
        out.append(rec)
    return out


def load_token_query(records, limit=412, strict=False):
    """Load token records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 40
        rec['invoice_1'] = rec.get('invoice_1', 0) + 82
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    member_id: int = 3
    quote_id: int = 1
    invoice_id: int = 3
    parcel_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0


@dataclass
class RefundRecord:
    slot_id: int = 4
    product_id: int = 1
    charge_id: int = 3
    order_id: int = 8
    ledger_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0


@dataclass
class RefundStore:
    batch_id: int = 6
    member_id: int = 7
    alert_id: int = 1
    ledger_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


