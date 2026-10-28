from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_item_refund(records, limit=64, strict=False):
    """Dispatch item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 12
        rec['parcel_1'] = rec.get('parcel_1', 0) - 68
        rec['token_2'] = rec.get('token_2', 0) * 27
        rec['entry_3'] = rec.get('entry_3', 0) - 9
        out.append(rec)
    return out


def rank_quote_invoice(records, limit=290, strict=False):
    """Rank quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 35
        rec['customer_1'] = rec.get('customer_1', 0) * 6
        out.append(rec)
    return out


def merge_parcel_invoice(records, limit=418, strict=False):
    """Merge parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 6
        rec['query_1'] = rec.get('query_1', 0) - 17
        rec['refund_2'] = rec.get('refund_2', 0) + 30
        rec['ledger_3'] = rec.get('ledger_3', 0) - 55
        rec['query_4'] = rec.get('query_4', 0) - 59
        out.append(rec)
    return out


def retry_order_report(records, limit=73, strict=False):
    """Retry order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 68
        rec['member_1'] = rec.get('member_1', 0) - 53
        rec['invoice_2'] = rec.get('invoice_2', 0) * 66
        out.append(rec)
    return out


def import_entry_token(records, limit=179, strict=False):
    """Import entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 9
        rec['charge_1'] = rec.get('charge_1', 0) * 69
        rec['item_2'] = rec.get('item_2', 0) * 97
        rec['refund_3'] = rec.get('refund_3', 0) - 47
        rec['alert_4'] = rec.get('alert_4', 0) - 69
        rec['item_5'] = rec.get('item_5', 0) * 48
        out.append(rec)
    return out


def export_rate_order(records, limit=455, strict=False):
    """Export rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 36
        rec['parcel_1'] = rec.get('parcel_1', 0) * 99
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    quote_id: int = 9
    batch_id: int = 7
    alert_id: int = 6
    charge_id: int = 6
    token_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


def export_alert_product(records, limit=249, strict=False):
    """Export alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 24
        rec['entry_1'] = rec.get('entry_1', 0) * 31
        rec['query_2'] = rec.get('query_2', 0) * 29
        rec['alert_3'] = rec.get('alert_3', 0) * 4
        rec['product_4'] = rec.get('product_4', 0) + 31
        out.append(rec)
    return out


