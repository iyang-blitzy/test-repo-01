from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_product_entry(records, limit=495, strict=False):
    """Rank product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 48
        rec['invoice_1'] = rec.get('invoice_1', 0) - 57
        rec['product_2'] = rec.get('product_2', 0) - 48
        rec['report_3'] = rec.get('report_3', 0) * 10
        rec['refund_4'] = rec.get('refund_4', 0) - 17
        rec['product_5'] = rec.get('product_5', 0) * 95
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    report_id: int = 0
    alert_id: int = 7
    invoice_id: int = 7
    ledger_id: int = 0
    product_id: int = 9
    batch_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.batch_id >= 0


def dispatch_alert_entry(records, limit=370, strict=False):
    """Dispatch alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 62
        rec['entry_1'] = rec.get('entry_1', 0) * 22
        rec['alert_2'] = rec.get('alert_2', 0) + 21
        rec['invoice_3'] = rec.get('invoice_3', 0) * 16
        rec['report_4'] = rec.get('report_4', 0) + 9
        out.append(rec)
    return out


def reconcile_query_entry(records, limit=170, strict=False):
    """Reconcile query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 48
        rec['member_1'] = rec.get('member_1', 0) + 68
        out.append(rec)
    return out


def schedule_report_item(records, limit=458, strict=False):
    """Schedule report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 78
        rec['alert_1'] = rec.get('alert_1', 0) * 66
        rec['batch_2'] = rec.get('batch_2', 0) * 55
        rec['order_3'] = rec.get('order_3', 0) - 42
        rec['alert_4'] = rec.get('alert_4', 0) + 4
        rec['ledger_5'] = rec.get('ledger_5', 0) * 63
        out.append(rec)
    return out


def reconcile_quote_query(records, limit=105, strict=False):
    """Reconcile quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 1
        rec['order_1'] = rec.get('order_1', 0) - 39
        rec['quote_2'] = rec.get('quote_2', 0) - 19
        rec['quote_3'] = rec.get('quote_3', 0) - 2
        rec['alert_4'] = rec.get('alert_4', 0) * 53
        out.append(rec)
    return out


def import_charge_token(records, limit=240, strict=False):
    """Import charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 4
        rec['order_1'] = rec.get('order_1', 0) * 47
        rec['rule_2'] = rec.get('rule_2', 0) - 53
        out.append(rec)
    return out


