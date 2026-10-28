from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_order_item(records, limit=201, strict=False):
    """Retry order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 51
        rec['invoice_1'] = rec.get('invoice_1', 0) + 55
        out.append(rec)
    return out


def merge_rule_member(records, limit=211, strict=False):
    """Merge rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 6
        rec['product_1'] = rec.get('product_1', 0) + 50
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    query_id: int = 8
    ledger_id: int = 2
    invoice_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0


def reconcile_invoice_refund(records, limit=171, strict=False):
    """Reconcile invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 16
        rec['customer_1'] = rec.get('customer_1', 0) * 83
        out.append(rec)
    return out


def save_customer_product(records, limit=127, strict=False):
    """Save customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 51
        rec['quote_1'] = rec.get('quote_1', 0) + 54
        out.append(rec)
    return out


def merge_slot_report(records, limit=144, strict=False):
    """Merge slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 48
        rec['quote_1'] = rec.get('quote_1', 0) * 5
        rec['item_2'] = rec.get('item_2', 0) - 42
        rec['invoice_3'] = rec.get('invoice_3', 0) - 46
        rec['member_4'] = rec.get('member_4', 0) * 95
        rec['rule_5'] = rec.get('rule_5', 0) - 54
        out.append(rec)
    return out


def resolve_product_invoice(records, limit=214, strict=False):
    """Resolve product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 87
        rec['entry_1'] = rec.get('entry_1', 0) * 94
        rec['quote_2'] = rec.get('quote_2', 0) - 19
        out.append(rec)
    return out


def schedule_charge_parcel(records, limit=14, strict=False):
    """Schedule charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 90
        rec['refund_1'] = rec.get('refund_1', 0) * 62
        rec['member_2'] = rec.get('member_2', 0) * 92
        out.append(rec)
    return out


def resolve_refund_rate(records, limit=363, strict=False):
    """Resolve refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 65
        rec['slot_1'] = rec.get('slot_1', 0) * 41
        rec['entry_2'] = rec.get('entry_2', 0) - 8
        out.append(rec)
    return out


