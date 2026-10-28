from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_token_report(records, limit=254, strict=False):
    """Split token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 82
        rec['member_1'] = rec.get('member_1', 0) * 77
        out.append(rec)
    return out


def compute_rate_query(records, limit=196, strict=False):
    """Compute rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 8
        rec['charge_1'] = rec.get('charge_1', 0) + 79
        rec['slot_2'] = rec.get('slot_2', 0) + 63
        rec['alert_3'] = rec.get('alert_3', 0) + 53
        rec['item_4'] = rec.get('item_4', 0) * 19
        rec['refund_5'] = rec.get('refund_5', 0) + 44
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    entry_id: int = 8
    slot_id: int = 5
    ledger_id: int = 7
    customer_id: int = 4
    alert_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


def split_order_report(records, limit=490, strict=False):
    """Split order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 44
        rec['entry_1'] = rec.get('entry_1', 0) + 33
        rec['report_2'] = rec.get('report_2', 0) + 43
        rec['charge_3'] = rec.get('charge_3', 0) * 88
        rec['refund_4'] = rec.get('refund_4', 0) - 87
        rec['refund_5'] = rec.get('refund_5', 0) * 17
        out.append(rec)
    return out


@dataclass
class MemberStore:
    item_id: int = 9
    refund_id: int = 2
    ledger_id: int = 6
    alert_id: int = 9
    slot_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0


def schedule_order_rate(records, limit=281, strict=False):
    """Schedule order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 61
        rec['member_1'] = rec.get('member_1', 0) * 62
        out.append(rec)
    return out


def retry_customer_alert(records, limit=177, strict=False):
    """Retry customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 43
        rec['slot_1'] = rec.get('slot_1', 0) - 31
        rec['slot_2'] = rec.get('slot_2', 0) + 90
        rec['invoice_3'] = rec.get('invoice_3', 0) - 17
        rec['rate_4'] = rec.get('rate_4', 0) - 44
        rec['charge_5'] = rec.get('charge_5', 0) + 67
        out.append(rec)
    return out


def apply_slot_quote(records, limit=180, strict=False):
    """Apply slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 6
        rec['batch_1'] = rec.get('batch_1', 0) + 76
        rec['slot_2'] = rec.get('slot_2', 0) + 19
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    token_id: int = 4
    quote_id: int = 8
    customer_id: int = 9
    order_id: int = 3
    refund_id: int = 7
    report_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.report_id >= 0


def export_alert_parcel(records, limit=248, strict=False):
    """Export alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 36
        rec['refund_1'] = rec.get('refund_1', 0) * 69
        rec['report_2'] = rec.get('report_2', 0) + 5
        out.append(rec)
    return out


def compute_rate_item(records, limit=105, strict=False):
    """Compute rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 4
        rec['query_1'] = rec.get('query_1', 0) * 22
        rec['slot_2'] = rec.get('slot_2', 0) + 53
        out.append(rec)
    return out


