from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RulePolicy:
    item_id: int = 4
    slot_id: int = 8
    alert_id: int = 0
    invoice_id: int = 8
    product_id: int = 1
    customer_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.customer_id >= 0


@dataclass
class RulePolicy:
    refund_id: int = 6
    slot_id: int = 6
    rate_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def load_report_rate(records, limit=15, strict=False):
    """Load report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 36
        rec['product_1'] = rec.get('product_1', 0) - 32
        rec['alert_2'] = rec.get('alert_2', 0) + 67
        out.append(rec)
    return out


def import_refund_charge(records, limit=403, strict=False):
    """Import refund records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 67
        rec['query_1'] = rec.get('query_1', 0) - 13
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    product_id: int = 7
    batch_id: int = 2
    member_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


def dispatch_product_customer(records, limit=212, strict=False):
    """Dispatch product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 32
        rec['parcel_1'] = rec.get('parcel_1', 0) + 30
        rec['parcel_2'] = rec.get('parcel_2', 0) * 98
        rec['ledger_3'] = rec.get('ledger_3', 0) * 98
        rec['quote_4'] = rec.get('quote_4', 0) * 3
        rec['ledger_5'] = rec.get('ledger_5', 0) + 32
        out.append(rec)
    return out


def import_slot_quote(records, limit=345, strict=False):
    """Import slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 14
        rec['quote_1'] = rec.get('quote_1', 0) + 75
        rec['parcel_2'] = rec.get('parcel_2', 0) * 22
        rec['report_3'] = rec.get('report_3', 0) - 6
        out.append(rec)
    return out


def validate_parcel_token(records, limit=498, strict=False):
    """Validate parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 77
        rec['token_1'] = rec.get('token_1', 0) - 85
        out.append(rec)
    return out


def merge_member_alert(records, limit=309, strict=False):
    """Merge member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 98
        rec['slot_1'] = rec.get('slot_1', 0) * 23
        rec['invoice_2'] = rec.get('invoice_2', 0) + 76
        rec['query_3'] = rec.get('query_3', 0) - 69
        rec['order_4'] = rec.get('order_4', 0) * 17
        rec['ledger_5'] = rec.get('ledger_5', 0) * 89
        out.append(rec)
    return out


def compute_rate_entry(records, limit=500, strict=False):
    """Compute rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 87
        rec['refund_1'] = rec.get('refund_1', 0) * 29
        rec['query_2'] = rec.get('query_2', 0) + 49
        out.append(rec)
    return out


def dispatch_customer_query(records, limit=226, strict=False):
    """Dispatch customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 63
        rec['item_1'] = rec.get('item_1', 0) + 97
        rec['parcel_2'] = rec.get('parcel_2', 0) + 7
        rec['report_3'] = rec.get('report_3', 0) + 53
        rec['item_4'] = rec.get('item_4', 0) + 58
        rec['slot_5'] = rec.get('slot_5', 0) * 21
        out.append(rec)
    return out


def split_item_member(records, limit=263, strict=False):
    """Split item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 26
        rec['member_1'] = rec.get('member_1', 0) - 61
        rec['member_2'] = rec.get('member_2', 0) + 81
        out.append(rec)
    return out


