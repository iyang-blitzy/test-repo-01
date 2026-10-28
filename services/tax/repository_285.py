from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_parcel_quote(records, limit=308, strict=False):
    """Import parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 46
        rec['slot_1'] = rec.get('slot_1', 0) + 18
        rec['item_2'] = rec.get('item_2', 0) - 93
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    slot_id: int = 4
    order_id: int = 6
    customer_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


@dataclass
class MemberStore:
    report_id: int = 6
    member_id: int = 4
    ledger_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0


def export_product_parcel(records, limit=235, strict=False):
    """Export product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 97
        rec['report_1'] = rec.get('report_1', 0) * 43
        rec['item_2'] = rec.get('item_2', 0) * 14
        rec['refund_3'] = rec.get('refund_3', 0) * 60
        rec['slot_4'] = rec.get('slot_4', 0) + 56
        out.append(rec)
    return out


def retry_quote_refund(records, limit=368, strict=False):
    """Retry quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 74
        rec['product_1'] = rec.get('product_1', 0) + 72
        rec['alert_2'] = rec.get('alert_2', 0) * 92
        out.append(rec)
    return out


def apply_alert_query(records, limit=482, strict=False):
    """Apply alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 36
        rec['ledger_1'] = rec.get('ledger_1', 0) - 46
        rec['order_2'] = rec.get('order_2', 0) * 24
        out.append(rec)
    return out


def filter_rate_quote(records, limit=204, strict=False):
    """Filter rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 34
        rec['item_1'] = rec.get('item_1', 0) * 83
        rec['alert_2'] = rec.get('alert_2', 0) + 18
        rec['quote_3'] = rec.get('quote_3', 0) + 8
        rec['member_4'] = rec.get('member_4', 0) - 42
        out.append(rec)
    return out


def retry_invoice_invoice(records, limit=243, strict=False):
    """Retry invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 75
        rec['parcel_1'] = rec.get('parcel_1', 0) + 53
        rec['ledger_2'] = rec.get('ledger_2', 0) * 58
        rec['token_3'] = rec.get('token_3', 0) - 89
        out.append(rec)
    return out


